#!/usr/bin/env python3
"""S01.1: create a complete, deterministic source-to-HKRPG migration ledger.
No module is marked implemented or source-verified by inference.
"""
import csv
import io
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / "vendor" / "dnd5e"
SRC = VENDOR / "source"
TPL = VENDOR / "templates"
MATRIX = {
    "activity": ("Действия HK", "target/check/reaction/cost/effects/chat/undo"),
    "advancement": ("Развитие HK", "Пути, черты, ранги, Метки, амулеты"),
    "actor": ("Актёры HK", "жук/НИП/существо, Сердца/Душа/Выносливость"),
    "item": ("Предметы HK", "12 HK типов, инвентарь, экипировка"),
    "chat": ("Чат и карточки HK", "броски, запрос реакции, GM подтверждение"),
    "dice": ("Кости HK", "d6 успехи 5–6, перебросы, инициатива"),
    "effect": ("Эффекты HK", "состояния, длительности, пассивные модификаторы"),
    "canvas": ("Сцена и токены HK", "canvas, HUD, дистанции, vision"),
    "combat": ("Бой HK", "ходы, атаки, реакции, повреждения"),
    "advancement-flow": ("Развитие HK", "выбор рангов и безопасная миграция"),
    "calendar": ("Мир HK", "календарь только при наличии правила"),
    "rest": ("Отдых HK", "восстановление, Сытость и Голод"),
    "journal": ("Журналы HK", "правила, миры, записи Мастера"),
    "compendium": ("Компендиумы HK", "контентные packs, drag/drop, поиск"),
    "inventory": ("Инвентарь HK", "экипировка, бонусы, Гео, износ"),
    "application": ("UI HK", "русский UI, формы, диалоги"),
    "sheet": ("Листы HK", "персонаж/НИП/предметы"),
    "config": ("Конфигурация HK", "настройки под оригинальные правила"),
    "setting": ("Настройки HK", "world/client settings"),
    "migration": ("Миграции HK", "dry-run, backup, защита UUID"),
    "registry": ("Реестр HK", "стабильные contentId и типы документов"),
    "region": ("Регионы HK", "свойства местности и состояния"),
    "tooltips": ("Подсказки HK", "русские подсказки из правил"),
    "drag-drop": ("Drag/drop HK", "предметы и персонажи"),
    "enricher": ("Разметка HK", "правила и встроенные ссылки"),
    "module-art": ("Арт HK", "только согласованные изображения"),
}

def categorize(path):
    lower = path.lower().replace("_", "-")
    checks = [
        "advancement", "activity", "combat", "rest", "chat", "dice", "canvas",
        "region", "compendium", "inventory", "calendar", "journal",
        "effect", "migration", "registry", "drag-drop", "enricher", "tooltips",
        "module-art", "settings", "config", "sheet", "actor", "item",
    ]
    for key in checks:
        if key in lower:
            substitute = "setting" if key == "settings" else key
            if substitute in MATRIX:
                return key, *MATRIX[substitute]
    return "application", *MATRIX["application"]

def imports(text):
    matches = re.findall(r"\bfrom\s+['\"]([^'\"]+)['\"]", text)
    return ";".join(sorted(set(matches)))

def main():
    # S01.1 is an irreversible one-time bootstrap: never overwrite manually reviewed rows.
    if (ROOT / "docs" / "TRACEABILITY.csv").exists():
        raise SystemExit(
            "PROTECTED: docs/TRACEABILITY.csv already exists. "
            "Never regenerate; use scripts/validate_checkpoint.py to verify it."
        )
    src_files = sorted(SRC.rglob("*.mjs"))
    tpl_files = sorted(TPL.rglob("*.hbs"))
    if (len(src_files), len(tpl_files)) != (350, 284):
        raise SystemExit(f"S01 gate: expected 350/284, got {len(src_files)}/{len(tpl_files)}")
    rows = []
    for kind, base, files in (
        ("SOURCE", SRC, src_files),
        ("TEMPLATE", TPL, tpl_files),
    ):
        for index, file in enumerate(files, 1):
            rel = file.relative_to(base).as_posix()
            category, target, contract = categorize(rel)
            dependencies = imports(file.read_text(encoding="utf-8")) if kind == "SOURCE" else ""
            rows.append({
                "id": f"S01-{kind[0]}-{index:03d}",
                "sourceFile": ("vendor/dnd5e/source/" if kind == "SOURCE" else "vendor/dnd5e/templates/") + rel,
                "kind": kind, "family": category, "hkrpgTarget": target,
                "targetContract": contract, "staticImports": dependencies,
                "hkRulePage": "TO_AUDIT",
                "implementation": "NOT_STARTED",
                "mappingReview": "NEEDS_MANUAL_REVIEW",
                "testEvidence": "NONE",
                "assetLicense": "MIT_CODE_OR_TEMPLATE__ASSET_REFERENCES_AUDIT"
            })
    if len(rows) != len(set(x["sourceFile"] for x in rows)):
        raise SystemExit("Duplicate source file in ledger")
    if len(rows) != 634:
        raise SystemExit("Unmapped source entries")
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output,fieldnames=list(rows[0].keys()),lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    dest = ROOT / "docs" / "TRACEABILITY.csv"
    dest.write_text(output.getvalue(),encoding="utf-8")

    counts = dict(sorted(Counter(r["family"] for r in rows).items()))
    evidence = ROOT / "docs" / "S01_INVENTORY.json"
    evidence.write_text(json.dumps({
        "stage":"S01.1", "status":"INVENTORY_ONLY_NOT_APPROVED",
        "sourceModules":350,"uiTemplates":284,"trackedFiles":634,
        "categories":counts,
        "notes":"Inferred category only; all 634 rows require semantic review before S01 DONE."
    },ensure_ascii=False,indent=2)+"\n", encoding="utf-8")
    state_path = ROOT / "docs" / "PROJECT_STATE.json"
    state = json.loads(state_path.read_text(encoding="utf-8"))
    if state.get("activeStage") != "S01" or state.get("status") not in ("NOT_STARTED","IN_PROGRESS"):
        raise SystemExit("S01 is not currently allowed")
    if state.get("completedStages") != ["S00"]:
        raise SystemExit("Cannot skip prior stage")
    state["status"] = "IN_PROGRESS"
    state["nextAction"] = "S01.2: inspect and approve semantic HKRPG replacements/dependencies for 634 ledger rows; do not jump to S02"
    state["sourceMapping"] = "S01.1_INVENTORY_634_UNREVIEWED"
    state["lastEvidence"] = "docs/TRACEABILITY.csv + docs/S01_INVENTORY.json; 350 sources/284 HBS"
    state_path.write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("S01.1 PASS: 350 SOURCE + 284 TEMPLATE => 634 ledger rows; semantic review remains pending")

if __name__ == "__main__":
    main()
