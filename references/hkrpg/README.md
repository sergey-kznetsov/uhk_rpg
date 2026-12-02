# Донорская библиотека HKRPG — REFERENCE ONLY

Основная система: [Фарлум](https://github.com/sergey-kznetsov/hk-rpg-foundry). D&D 5e 5.3.3 остаётся в корне этого репозитория, отдельно от `references/hkrpg/`. [SOURCES.json](SOURCES.json) — машинный индекс по механикам и pinned коммитам. SNAPSHOT означает выборочный архив кода (не полный пакет, не устанавливаемый дистрибутив); локальные PROVENANCE.json фиксируют blob SHA каждого файла и upstream. LINK_ONLY означает только чтение закреплённого upstream; не копировать код, данные или текст правил без разрешения.

## Маршрутизация поиска

| Задача | Первый источник | Дополнительно |
|---|---|---|
| d6, перебросы, инициатива | BCDice rolls/tests | Daniil rolls; сверять книгу |
| Атака, защита, урон, расход | Rose combat/chat | D&D source/module/documents/activity/ и карточки; собственный action-engine |
| Магия, область, длительность | Rose magic, brj496 techniques | D&D activity/cast только архитектура |
| Создание, черты, Пути, навыки | brj496 actor/progression, Bobafett actor | Daniil audit/traits; D&D Advancement |
| Снаряжение, амулеты, модификаторы | brj496 items, Bobafett items | Daniil items, D&D DataModels |
| Состояния, эффекты | brj496 effects, Bobafett effects | Daniil effects, Rose actor |
| Листы, инвентарь, HUD, чат | LazySelkie ui, brj496 ui | Rose ui/chat, WishToon, D&D templates |
| Баланс, симуляция | DrinkLemonade simulation | BCDice tests, собственная модель |
| Русские термины и аудит | Daniil audit, LazySelkie-ru | оригинал и утверждённые источники RUS v1.8 |

## Карточки источников

### brj496/UHkRPG
SNAPSHOT · MIT · Foundry 11 · 102 исходных файла (включая лицензию) · [upstream @ 1fcb499](https://github.com/brj496/UHkRPG/tree/1fcb4998594c4b3eb4012afffba697609e7c2625).
[Происхождение](./brj496/PROVENANCE.json).
- actor: [module/data/actor/templates/base-actor.mjs](./brj496/module/data/actor/templates/base-actor.mjs); [module/data/actor/character.mjs](./brj496/module/data/actor/character.mjs); [module/data/actor/npc.mjs](./brj496/module/data/actor/npc.mjs).
- items: [module/data/item/weapon.mjs](./brj496/module/data/item/weapon.mjs); [module/data/item/armor.mjs](./brj496/module/data/item/armor.mjs); [module/data/item/shield.mjs](./brj496/module/data/item/shield.mjs); [module/data/item/charm.mjs](./brj496/module/data/item/charm.mjs); [module/data/item/consumable.mjs](./brj496/module/data/item/consumable.mjs); [module/data/item/modifier.mjs](./brj496/module/data/item/modifier.mjs).
- progression: [module/data/item/path.mjs](./brj496/module/data/item/path.mjs); [module/data/item/trait.mjs](./brj496/module/data/item/trait.mjs); [module/data/item/proficiency.mjs](./brj496/module/data/item/proficiency.mjs).
- techniques: [module/data/item/technique.mjs](./brj496/module/data/item/technique.mjs); [module/documents/item.mjs](./brj496/module/documents/item.mjs).
- effects: [module/helpers/effects.mjs](./brj496/module/helpers/effects.mjs).
- ui: [module/sheets/actor-sheet.mjs](./brj496/module/sheets/actor-sheet.mjs); [module/sheets/item-sheet.mjs](./brj496/module/sheets/item-sheet.mjs).

### Bobafett89/UnofficialHKrpg
SNAPSHOT · MIT · Foundry 12 · 38 исходных файлов (включая лицензию) · [upstream @ b2d8c17](https://github.com/Bobafett89/UnofficialHKrpg/tree/b2d8c178f54e0ad4f77dc255408c0454144ec117).
[Происхождение](./bobafett89/PROVENANCE.json).
- actor: [documents/hkrpgActors.mjs](./bobafett89/documents/hkrpgActors.mjs).
- items: [documents/hkrpgItems.mjs](./bobafett89/documents/hkrpgItems.mjs).
- effects: [documents/hkrpgEffects.mjs](./bobafett89/documents/hkrpgEffects.mjs); [documents/hkrpgEffectSheet.mjs](./bobafett89/documents/hkrpgEffectSheet.mjs).
- ui: [documents/hkrpgActorSheet.mjs](./bobafett89/documents/hkrpgActorSheet.mjs); [documents/hkrpgItemSheet.mjs](./bobafett89/documents/hkrpgItemSheet.mjs).
- initialization: [hkrpg.mjs](./bobafett89/hkrpg.mjs); [system.json](./bobafett89/system.json).

### LazySelkie/hollow-knight-rpg
SNAPSHOT · MIT · Foundry 10 · 29 исходных файлов (включая лицензию) · [upstream @ 7e67b68](https://github.com/LazySelkie/hollow-knight-rpg/tree/7e67b68044e52ea7df236216ac8fc36669edcbed).
[Происхождение](./lazyselkie/PROVENANCE.json).
- actor: [module/actor.js](./lazyselkie/module/actor.js); [template.json](./lazyselkie/template.json).
- rolls: [module/helper.js](./lazyselkie/module/helper.js); [module/actor.js](./lazyselkie/module/actor.js).
- ui: [module/actor-sheet.js](./lazyselkie/module/actor-sheet.js); [module/item-sheet.js](./lazyselkie/module/item-sheet.js); [module/token.js](./lazyselkie/module/token.js).
- items: [module/item.js](./lazyselkie/module/item.js).

### bcdice/BCDice
SNAPSHOT · BSD-3-Clause · 3 исходных файлов (включая лицензию) · [upstream @ 8034de7](https://github.com/bcdice/BCDice/tree/8034de791014ca134a7b46e96e4604b59078e2c0).
[Происхождение](./bcdice/PROVENANCE.json).
- rolls: [lib/bcdice/game_system/TheUnofficialHollowKnightRPG.rb](./bcdice/lib/bcdice/game_system/TheUnofficialHollowKnightRPG.rb).
- tests: [test/data/TheUnofficialHollowKnightRPG.toml](./bcdice/test/data/TheUnofficialHollowKnightRPG.toml).

### Rose1Starlight/Hollow-Knight-RPG
LINK_ONLY · personal use per README; no redistribution permission confirmed · Foundry 14 claimed · [upstream @ 9b96d60](https://github.com/Rose1Starlight/Hollow-Knight-RPG/tree/9b96d600ccb1010a94ea1b5c5019ad5d305c9792).
- combat: [module/documents/item.mjs](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/module/documents/item.mjs); [module/documents/actor.mjs](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/module/documents/actor.mjs); [module/rolls/rolls.mjs](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/module/rolls/rolls.mjs).
- magic: [module/documents/item.mjs](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/module/documents/item.mjs); [module/rolls/rolls.mjs](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/module/rolls/rolls.mjs).
- chat: [module/hollow-knight.mjs](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/module/hollow-knight.mjs); [templates/chat/damage-card.hbs](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/templates/chat/damage-card.hbs).
- ui: [module/sheets/bug-sheet.mjs](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/module/sheets/bug-sheet.mjs); [templates/actors/bug-sheet.hbs](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/templates/actors/bug-sheet.hbs).

### DaniilDeyron/hollow-knight-rpg
LINK_ONLY · not specified · Foundry 13 · [upstream @ 73f160f](https://github.com/DaniilDeyron/hollow-knight-rpg/tree/73f160fd7f40dd6e4d3b393ba60303b3e659fe24).
- audit: [docs/BOOK_SYSTEM_AUDIT.md](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/docs/BOOK_SYSTEM_AUDIT.md); [docs/IMPLEMENTATION_STATUS.md](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/docs/IMPLEMENTATION_STATUS.md).
- rolls: [scripts/rolls/pool.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/scripts/rolls/pool.js); [scripts/rolls/chat-reroll.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/scripts/rolls/chat-reroll.js).
- traits: [scripts/data/trait-library.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/scripts/data/trait-library.js); [scripts/rules/trait-bonuses.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/scripts/rules/trait-bonuses.js); [scripts/rules/feature-sheet.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/scripts/rules/feature-sheet.js).
- items: [scripts/data/combat-equipment-library.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/scripts/data/combat-equipment-library.js); [scripts/rules/charm-tracker.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/scripts/rules/charm-tracker.js).
- effects: [scripts/data/effects-catalog.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/scripts/data/effects-catalog.js).
- resources: [scripts/rules/resource-tracker.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/scripts/rules/resource-tracker.js).
- ui: [scripts/sheets/character-sheet.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/scripts/sheets/character-sheet.js).
- tests: [tests/roll-pool.test.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/tests/roll-pool.test.js); [tests/chat-reroll.test.js](https://github.com/DaniilDeyron/hollow-knight-rpg/blob/73f160fd7f40dd6e4d3b393ba60303b3e659fe24/tests/chat-reroll.test.js).

### WishToon/Hollow-Knight-RPG
LINK_ONLY · not specified · Foundry 12 + Custom System Builder · [upstream @ 2416ce4](https://github.com/WishToon/Hollow-Knight-RPG/tree/2416ce41e66d8e09c457030572a781b1aef639b8).
- ui: [README.md](https://github.com/WishToon/Hollow-Knight-RPG/blob/2416ce41e66d8e09c457030572a781b1aef639b8/README.md); [fvtt-Actor-template-3wTksSztvfnl8ZRf.json](https://github.com/WishToon/Hollow-Knight-RPG/blob/2416ce41e66d8e09c457030572a781b1aef639b8/fvtt-Actor-template-3wTksSztvfnl8ZRf.json); [fvtt-Actor-template-npc-pjMrwbUgCwhGZo1G.json](https://github.com/WishToon/Hollow-Knight-RPG/blob/2416ce41e66d8e09c457030572a781b1aef639b8/fvtt-Actor-template-npc-pjMrwbUgCwhGZo1G.json).

### DrinkLemonade/HKRPGDiceRoller
LINK_ONLY · not specified · [upstream @ eaac3b7](https://github.com/DrinkLemonade/HKRPGDiceRoller/tree/eaac3b737d7de0d45d650c87d1b516a45cac1adb).
- simulation: [diceroller.py](https://github.com/DrinkLemonade/HKRPGDiceRoller/blob/eaac3b737d7de0d45d650c87d1b516a45cac1adb/diceroller.py).

### LazySelkie/hollow-knight-rpg-ru
LINK_ONLY · not specified; rule text excluded · [upstream @ b0b3e14](https://github.com/LazySelkie/hollow-knight-rpg-ru/tree/b0b3e1454080ec9ca6978de6bee0b45643962c1c).
- documentation: [README.rst](https://github.com/LazySelkie/hollow-knight-rpg-ru/blob/b0b3e1454080ec9ca6978de6bee0b45643962c1c/README.rst).

## Известные ограничения и критерии

Rose: в actor.mjs магический урон обходит ПУ, сон не проверяет Сытость, нижний предел Сытости -100; в item.mjs truthy fallback качества 0 и принудительный расход Славы; обработчик магии не завершает все эффекты. Сверять общие и специальные правила, не принимать формулы за эталон. BCDice: ability_roll считает failed_roll от базового числа костей, не учитывая бонус; проверить перебросы с модификаторами. brj496: item.roll — общий бросок или описание. LazySelkie заброшен. WishToon — шаблоны CSB, не самостоятельный движок. Статический анализ, live Foundry не проверен. Не копировать чужие игровые данные, ассеты, пакеты или защищённые тексты. Не считать открытый GitHub разрешением на распространение.

## Обязательный протокол

1. Найти механизм в таблице и SOURCES.json, прочитать точный файл. Сначала искать HKRPG, затем D&D для архитектуры Foundry; сравнить с текущим кодом Фарлума.
2. Сверить формулу, стоимость, цели, исключения и порядок действий по книге RUS v1.8/утверждённым дополнениям, фиксировать страницу. При расхождении книга/согласованный HOME RULE важнее доноров.
3. Выбрать минимальный подход: LINK_ONLY — собственная реализация идеи, не копирование выражения кода; MIT/BSD — сохранять notices и происхождение в основном репозитории. Записать источник, commit, путь, лицензию, решение, тесты, известные пробелы.
4. Реализовать только в hk-rpg-foundry/main. Сохранять system.id, UUID, мир, утверждённый контент, права, существующие механики; не использовать чужой runtime или манифест. Тестировать отдельно, не запускать GitHub Actions. Не объявлять донорскую запись внедрённой до проверки.

## Расширенный каталог (02.12.2026)

[Игровые материалы, настройки, паки, миры, НИПы и релизы](GAME_MATERIALS.md) · [полная пофайловая опись upstream](INVENTORY.json). Для восьми HKRPG-репозиториев добавлены закреплённые Git submodules в `references/upstream/`: доступ к полным оригиналам без перепубликации их файлов. Снимки MIT/BSD расширены; при поиске механик сначала обращаться к ним, затем к full upstream по необходимости.
