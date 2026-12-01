#!/usr/bin/env python3
"""Read-only, fail-closed cross-chat checkpoint validator for Farlum 2.0.

Checks file inventory, strict sequential reviews, and canonical active item.
It does NOT declare a game-rule review, implementation or Foundry E2E complete.
"""
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
STAGES = [f"S{i:02d}" for i in range(20)]
FIELDS = [
    "id", "sourceFile", "kind", "family", "hkrpgTarget", "targetContract",
    "staticImports", "hkRulePage", "implementation", "mappingReview",
    "testEvidence", "assetLicense"
]
REVIEWED = {
    "ARCH_REVIEWED_HK_RULES_PENDING",
    "SEMANTIC_REVIEWED",
    "NOT_APPLICABLE_REVIEWED",
}
FINAL_REVIEWED = {"SEMANTIC_REVIEWED", "NOT_APPLICABLE_REVIEWED"}
UNREVIEWED = "NEEDS_MANUAL_REVIEW"


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def validate_checkpoint(root: Path):
    state = json.loads((root / "docs" / "PROJECT_STATE.json").read_text(encoding="utf-8"))
    completed = state.get("completedStages")
    active = state.get("activeStage")
    require(isinstance(completed, list), "completedStages must be a list")
    require(completed == STAGES[:len(completed)], "Completed stages are not a prefix of S00...S19")
    require(
        (active == STAGES[len(completed)] if len(completed) < len(STAGES) else active is None),
        f"Unexpected activeStage {active}: stage jump or duplicate"
    )
    require(state.get("branch") == "main", "Only main is canonical")
    require(state.get("repository") == "sergey-kznetsov/uhk_rpg", "Repository changed")
    require(state.get("hnWorld") == "NO_MIGRATION", "Protected world migration status changed")
    require(state.get("status") in ("NOT_STARTED", "IN_PROGRESS", "BLOCKED", "DONE"),
            "Unexpected stage status")
    require(not (state.get("status") == "DONE" and active == "S01"),
            "S01 cannot be DONE before formal acceptance/advance")

    csv_file = root / "docs" / "TRACEABILITY.csv"
    require(csv_file.is_file(), "Missing canonical 634-row ledger")
    with csv_file.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        require(reader.fieldnames == FIELDS, "Ledger header/schema modified")
        rows = list(reader)
    require(len(rows) == 634, f"Expected exactly 634 rows, got {len(rows)}")
    expected = [f"S01-S-{i:03d}" for i in range(1, 351)]
    expected += [f"S01-T-{i:03d}" for i in range(1, 285)]
    require([r["id"] for r in rows] == expected, "IDs/order changed; do not skip/reorder")
    for row in rows:
        ident = row["id"]
        kind = "SOURCE" if ident.startswith("S01-S-") else "TEMPLATE"
        prefix = ("vendor/dnd5e/source/" if kind == "SOURCE" else "vendor/dnd5e/templates/")
        require(row["kind"] == kind, f"Wrong kind at {ident}")
        relative = row["sourceFile"]
        require(relative.startswith(prefix) and ".." not in Path(relative).parts,
                f"Invalid source path at {ident}")
        require((root / relative).is_file(), f"Missing vendor file at {ident}: {relative}")
        require(bool(row["hkrpgTarget"]) and bool(row["targetContract"]), f"Missing contract at {ident}")
        require(row["mappingReview"] in REVIEWED | {UNREVIEWED},
                f"Unknown review state at {ident}")
        require(row["implementation"] in {"NOT_STARTED", "IN_PROGRESS", "DONE", "BLOCKED"},
                f"Invalid implementation state at {ident}")
    review_count = 0
    saw_unreviewed = False
    for row in rows:
        if row["mappingReview"] == UNREVIEWED:
            saw_unreviewed = True
            require(row["implementation"] == "NOT_STARTED",
                    f"Unreviewed source was implemented: {row['id']}")
            continue
        require(not saw_unreviewed, f"Non-sequential review at {row['id']}")
        require(row["hkRulePage"] != "TO_AUDIT", f"No review reference at {row['id']}")
        review_count += 1

    # S01 requires two fully sequential passes. Architecture reviews cannot
    # masquerade as source-verified semantic reviews or unlock S02.
    semantic_count = sum(r["mappingReview"] in FINAL_REVIEWED for r in rows)

    if "S01" in completed:
        require(review_count == 634, "S01 cannot finish while files remain unreviewed")
        require(all(r["mappingReview"] in FINAL_REVIEWED for r in rows),
                "S01 cannot finish with ARCH_REVIEWED_HK_RULES_PENDING")
        require((root / "docs" / "S01_ACCEPTANCE.md").exists(),
                "S01 requires final evidence/acceptance report")
    if active == "S01":
        require(state.get("status") in ("IN_PROGRESS", "BLOCKED", "NOT_STARTED"),
                "Invalid S01 status")
        require(state.get("stageTotalItems") == 634,
                "S01 stageTotalItems should be 634")
        require(state.get("reviewedItems") == review_count,
                f"State reviewedItems={state.get('reviewedItems')}; counted {review_count}")
        phase = state.get("reviewPhase")
        if phase == "ARCHITECTURE":
            require(review_count < 634,
                    "Architecture pass is complete: switch to SEMANTIC pass in the same commit")
            require(semantic_count == 0,
                    "Cannot mark semantic reviews during the architecture pass")
            next_item = rows[review_count]["id"]
        elif phase == "SEMANTIC":
            require(review_count == 634,
                    "Cannot enter SEMANTIC pass before 634 architecture reviews")
            saw_unverified_semantics = False
            for row in rows:
                if row["mappingReview"] not in FINAL_REVIEWED:
                    saw_unverified_semantics = True
                else:
                    require(not saw_unverified_semantics,
                            f"Non-sequential semantic review at {row['id']}")
            next_item = rows[semantic_count]["id"] if semantic_count < 634 else "S01-ACCEPTANCE"
        else:
            raise ValueError(f"Unknown S01 reviewPhase: {phase!r}")
        require(state.get("semanticReviewedItems") == semantic_count,
                f"semanticReviewedItems mismatch: expected {semantic_count}")
        require(state.get("nextItemId") == next_item,
                f"Next should be {next_item}, not {state.get('nextItemId')}")
        require(next_item in state.get("nextAction", ""),
                "Human-readable nextAction contradicts nextItemId")
        require(state.get("vendorRuntime") == "REFERENCE_ONLY_NOT_HKRPG",
                "Vendor baseline cannot be declared HK runtime during S01")
        require(state.get("foundryE2E") == "NOT_RUN",
                "S01 architecture review cannot claim Foundry E2E")
        print(f"PASS: S00 complete; S01 {phase}: architecture={review_count}/634, semantic={semantic_count}/634; next {next_item}; "
              "runtime NOT_STARTED, Foundry E2E NOT_RUN")
    else:
        print(f"PASS: stages prefix valid, active {active}, ledger {review_count}/634")
    return state, rows


if __name__ == "__main__":
    try:
        validate_checkpoint(ROOT)
    except (ValueError, KeyError, OSError, json.JSONDecodeError) as error:
        print(f"CHECKPOINT FAILED: {error}", file=sys.stderr)
        sys.exit(1)
