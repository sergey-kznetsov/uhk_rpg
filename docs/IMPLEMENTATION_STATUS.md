# Журнал исполнения Фарлум 2.0

**2026-12-02 — S00 / IN_PROGRESS.** Новый `sergey-kznetsov/uhk_rpg` пустой кроме README. Проверен исходный пользовательский ZIP версии dnd5e 5.3.3: 1536 ZIP-элементов, 350 модулей в sourcemap и 284 .hbs. Проверено: MIT лицензия программного кода, отдельные ограничительные лицензии на tokens, ui/official, svg/schools, icons/spell-tiers. Пять SHA-256 критических исходных файлов и полный ZIP SHA зафиксированы в `scripts/bootstrap_vendor.py` / `MASTER_PLAN.md`.

Создан механизм воспроизводимого программного импорта из официального release-5.3.3 с проверкой SHA. Он переносит только программный эталон в `vendor/dnd5e/`, не в runtime HKRPG. Workflow сам обновляет `docs/PROJECT_STATE.json` на `S00 DONE → S01 NOT_STARTED` **только после проверки копии 350 файлов, 284 шаблонов и строгой лицензии**. Тест в реальной Foundry не выполнялся.

**Следующее действие:** проверить статус и вывод GitHub Actions `S00 import verified dnd5e MIT source baseline`. Если неуспех — исправить ТОЛЬКО S00. Если успех — начать S01, карту всех модулей и зависимостей.

Обязательные запреты: нельзя называть вендорный dnd5e рабочим Фарлумом; не переносить неразрешённые ассеты, не трогать старый `hn` и утверждённую графику.


## 2026-12-02 — S00 DONE / S01.1 INITIALIZED

[GitHub Actions S00 SUCCESS](https://github.com/sergey-kznetsov/uhk_rpg/actions/runs/46737837948), коммит `9d0dda9f57a83afd8f05755694fb4e3343ab677e`: 5 SHA-256 исходных файлов совпали с присланным dnd5e.zip; импортированы 350 .mjs, 284 .hbs, bundled JS/CSS и MIT LICENSE. Ограниченные лицензиями изображения, токены, шрифты, D&D пакеты не импортированы. S00 DONE подтверждается кодом `scripts/verify_vendor.py` и состоянием `docs/PROJECT_STATE.json`.

Следующий единственный этап: S01.1 — создать полную пофайловую ведомость; после проверки перейти к S01.2 (ручной аудит соответствий). Нельзя перескакивать к S02 или объявлять Foundry runtime существующим.


## 2026-12-02 — S01.1 DONE / S01.2 batch 001 ARCH_REVIEWED

[Actions S01.1 SUCCESS](https://github.com/sergey-kznetsov/uhk_rpg/actions/runs/46738257484), `docs/TRACEABILITY.csv` содержит 634 исходные позиции: 350 .mjs и 284 .hbs, их статические импорты и целевые категории HKRPG. Это автоматическая полнота файлов, НЕ полнота семантического анализа.

Ручной архитектурный аудит первых пяти строк: `docs/S01_REVIEW_001.md` — `dnd5e.mjs`, Accordion, ActivityChoiceDialog, ActivitySheet, ActivityUsageDialog. Решены направления переноса, не менялись игровые механики. **Следующая строго S01-S-006** `attack-sheet.mjs`, этап S02 запрещён до закрытия S01.
