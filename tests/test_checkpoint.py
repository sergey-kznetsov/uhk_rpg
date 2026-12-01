"""Regression tests for the canonical, fail-closed cross-chat project checkpoint."""
import csv
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from scripts.validate_checkpoint import validate_checkpoint

REPO = Path(__file__).resolve().parents[1]


class CheckpointGuardTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()
        (self.root / "vendor").mkdir()
        (self.root / "vendor" / "dnd5e").symlink_to(
            (REPO / "vendor" / "dnd5e").resolve(), target_is_directory=True
        )
        for name in ("PROJECT_STATE.json", "TRACEABILITY.csv"):
            shutil.copyfile(REPO / "docs" / name, self.root / "docs" / name)

    def tearDown(self):
        self.temp.cleanup()

    def state(self):
        return json.loads((self.root / "docs" / "PROJECT_STATE.json").read_text(encoding="utf-8"))

    def put_state(self, state):
        (self.root / "docs" / "PROJECT_STATE.json").write_text(
            json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    def rows(self):
        with (self.root / "docs" / "TRACEABILITY.csv").open(newline="", encoding="utf-8") as stream:
            reader = csv.DictReader(stream)
            return list(reader), list(reader.fieldnames)

    def put_rows(self, rows, fields):
        with (self.root / "docs" / "TRACEABILITY.csv").open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)

    def test_existing_checkpoint_valid(self):
        state, rows = validate_checkpoint(self.root)
        self.assertEqual(state["nextItemId"], "S01-S-007")
        self.assertEqual(state["reviewedItems"], 6)
        self.assertEqual(len(rows), 634)

    def test_reject_skipping_seventh_review(self):
        rows, fields = self.rows()
        rows[7]["mappingReview"] = "ARCH_REVIEWED_HK_RULES_PENDING"
        rows[7]["hkRulePage"] = "S01_FAKE_AUDIT"
        self.put_rows(rows, fields)
        with self.assertRaisesRegex(ValueError, "Non-sequential review at S01-S-008"):
            validate_checkpoint(self.root)

    def test_reject_wrong_next_item(self):
        state = self.state()
        state["nextItemId"] = "S01-S-009"
        self.put_state(state)
        with self.assertRaisesRegex(ValueError, "Next should be S01-S-007"):
            validate_checkpoint(self.root)

    def test_reject_wrong_review_count(self):
        state = self.state()
        state["reviewedItems"] = 7
        self.put_state(state)
        with self.assertRaisesRegex(ValueError, "counted 6"):
            validate_checkpoint(self.root)

    def test_reject_stage_jump(self):
        state = self.state()
        state["completedStages"] = ["S00", "S02"]
        state["activeStage"] = "S03"
        self.put_state(state)
        with self.assertRaisesRegex(ValueError, "not a prefix"):
            validate_checkpoint(self.root)

    def test_reject_premature_S01_completion(self):
        state = self.state()
        state["completedStages"] = ["S00", "S01"]
        state["activeStage"] = "S02"
        self.put_state(state)
        with self.assertRaisesRegex(ValueError, "S01 cannot finish"):
            validate_checkpoint(self.root)

    def test_reject_fake_foundry_e2e(self):
        state = self.state()
        state["foundryE2E"] = "PASS"
        self.put_state(state)
        with self.assertRaisesRegex(ValueError, "cannot claim Foundry E2E"):
            validate_checkpoint(self.root)

    def test_reject_semantic_pass_early(self):
        state = self.state()
        state["reviewPhase"] = "SEMANTIC"
        self.put_state(state)
        with self.assertRaisesRegex(ValueError, "before 634 architecture reviews"):
            validate_checkpoint(self.root)

    def test_reject_marked_semantics_during_architecture_pass(self):
        rows, fields = self.rows()
        rows[0]["mappingReview"] = "SEMANTIC_REVIEWED"
        self.put_rows(rows, fields)
        with self.assertRaisesRegex(ValueError, "Cannot mark semantic reviews"):
            validate_checkpoint(self.root)

    def test_generator_cannot_erase_reviews(self):
        result = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "s01_generate_inventory.py"), "unused.zip"],
            text=True, capture_output=True, cwd=REPO
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("PROTECTED", result.stderr)


if __name__ == "__main__":
    unittest.main()
