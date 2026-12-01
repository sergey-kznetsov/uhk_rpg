#!/usr/bin/env python3
"""Проверка фактического завершения S00. Fail closed."""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
v = root / "vendor" / "dnd5e"
index = json.loads((v / "PROVENANCE.json").read_text())
assert len(list((v / "source").rglob("*.mjs"))) == 350, "350 source modules required"
assert len(list((v / "templates").rglob("*.hbs"))) == 284, "284 templates required"
for path in ("LICENSE.txt", "dnd5e.mjs", "dnd5e.css", "original-system.json"):
    assert (v / path).is_file(), f"Missing: {path}"
for forbidden in ("icons", "tokens", "ui", "fonts", "packs", "lang"):
    assert not (v / forbidden).exists(), f"Unlicensed/unsafe directory: {forbidden}"
assert index["sourceModules"] == 350 and index["handlebarsTemplates"] == 284
state = json.loads((root / "docs" / "PROJECT_STATE.json").read_text())
assert state["completedStages"] == ["S00"], "Stage order violated"
assert state["activeStage"] == "S01" and state["status"] == "NOT_STARTED"
assert state["foundryE2E"] == "NOT_RUN"
print("PASS: verified S00 baseline; no protected assets, next S01")
