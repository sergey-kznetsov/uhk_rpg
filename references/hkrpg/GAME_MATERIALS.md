# Полный каталог игровых материалов и upstream — 02.12.2026

**REFERENCE ONLY.** [INVENTORY.json](INVENTORY.json) содержит каждый файл закреплённого дерева восьми репозиториев и три относящихся к HKRPG файла BCDice, их размеры и Git blob SHA. [SOURCES.json](SOURCES.json) связывает задачи, права, коммиты и пути. Разрешённые программные исходники MIT/BSD сохранены отдельно; `references/upstream/` содержит gitlinks на исходные репозитории целиком (не копии в истории нашего Git). Для LINK_ONLY отсутствует установленное право на перепубликацию. Скачивать оригиналы отдельно для личного исследования, не включать их содержимое в публичный Git. Ни один upstream не является зависимостью Фарлума.

## Rose1Starlight — Foundry v14
[Закреплённое дерево](https://github.com/Rose1Starlight/Hollow-Knight-RPG/tree/9b96d600ccb1010a94ea1b5c5019ad5d305c9792). Лицензия: README ограничивает личным использованием; в system.json указано LICENSE.txt, которого в дереве нет. Не копировать код, пакеты, фон или другие материалы в публичную систему без разрешения.

- [Модули](https://github.com/Rose1Starlight/Hollow-Knight-RPG/tree/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/module): 19 файлов, Actor/Item, броски, настройки, помощники, регистрация, листы. [settings.mjs](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/module/settings.mjs) регистрирует autoSoak (world), showRollDetails (client), deathDoorRecovery (world); наличие настройки не доказывает, что она подключена к исполнению.
- [Шаблоны](https://github.com/Rose1Starlight/Hollow-Knight-RPG/tree/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/templates): 15 файлов Actor/Item/Chat, модели в template.json, CSS, EN/PT-BR, фон.
- [Паки](https://github.com/Rose1Starlight/Hollow-Knight-RPG/tree/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/packs): 9 директорий, 59 файлов LevelDB. В пяти есть ненулевые .ldb:

| Пак | Файл .ldb | Размер |
|---|---|---:|
| arcana | 000021.ldb | 91228 |
| arts | 000043.ldb | 29865 |
| charms | 000021.ldb | 52484 |
| paths | 000043.ldb | 20775 |
| traits | 000043.ldb | 61507 |

Остальные armor, consumables, equipment, weapons содержат служебные файлы и пустые журналы, ненулевых .ldb не обнаружено. Это не доказательство пустоты или полноты базы; записи не декодированы. [Манифест](https://github.com/Rose1Starlight/Hollow-Knight-RPG/blob/9b96d600ccb1010a94ea1b5c5019ad5d305c9792/system.json) регистрирует 6 паков (traits, paths, arts, arcana, charms, equipment), но указывает пути packs/*.db вместо фактических директорий packs/*; проверить совместимость в отдельном мире. Ветка main одна, релиз V1 без прикреплённых файлов. Самостоятельных Foundry module.json, worlds/ или отдельной кампании в дереве нет.

## WishToon — Foundry 12, Custom System Builder 4.8.5
[Закреплённое дерево](https://github.com/WishToon/Hollow-Knight-RPG/tree/2416ce41e66d8e09c457030572a781b1aef639b8). [Релиз](https://github.com/WishToon/Hollow-Knight-RPG/releases/tag/Foundry_VTT_v12). Зависимость [Custom System Builder](https://gitlab.com/custom-system-builder/custom-system-builder). README описывает листы, энциклопедию, расчёт веса, техники, Метки, Пути и эффекты. Автор предупреждает о замене данных мира; никогда не распаковывать data.zip поверх рабочего Foundry. Доступны:
- [data.zip](https://github.com/WishToon/Hollow-Knight-RPG/blob/2416ce41e66d8e09c457030572a781b1aef639b8/data.zip) — 10 280 960 байт;
- [npcs.zip](https://github.com/WishToon/Hollow-Knight-RPG/blob/2416ce41e66d8e09c457030572a781b1aef639b8/npcs.zip) — 3 124 045 байт;
- [шаблон PC](https://github.com/WishToon/Hollow-Knight-RPG/blob/2416ce41e66d8e09c457030572a781b1aef639b8/fvtt-Actor-template-3wTksSztvfnl8ZRf.json) и [шаблон NPC](https://github.com/WishToon/Hollow-Knight-RPG/blob/2416ce41e66d8e09c457030572a781b1aef639b8/fvtt-Actor-template-npc-pjMrwbUgCwhGZo1G.json) — крупные Actor JSON;
- [Cone Templates.png](https://github.com/WishToon/Hollow-Knight-RPG/blob/2416ce41e66d8e09c457030572a781b1aef639b8/Cone%20Templates.png) — визуальная схема.
Архивы и большие JSON не распакованы и не прочитаны по записям; не заявлять количество НИПов, сцен, предметов или проверенную полноту.

## DaniilDeyron — Foundry 13
[Дерево](https://github.com/DaniilDeyron/hollow-knight-rpg/tree/73f160fd7f40dd6e4d3b393ba60303b3e659fe24), [релиз 0.1.100](https://github.com/DaniilDeyron/hollow-knight-rpg/releases/tag/v0.1.100). 26 scripts, 20 tests, русская локализация, два документа аудита, 31 ZIP в dist. Полезно: каталоги черт/экипировки/состояний, проверки, выборочные перебросы, листы, оформление, ресурсы. 33 ветки перечислены в GitHub; ветки feature/fix/patch — альтернативные реализации; не считать автоматически новее main. Не копировать без лицензии. Для изучения предыдущих версий сверять конкретный commit, не смешивать dist с исходниками.

## Остальные
- brj496: полные исходные модели, шаблоны, CSS/SCSS и локализация; 102 выбранных программных и документационных файла. packs содержит только .gitattributes. Ветка develop отстаёт от main на 6 коммитов, уникальных новых изменений не обнаружено.
- Bobafett89: 38 файлов кода/шаблонов/локализации, [релиз 0.3](https://github.com/Bobafett89/UnofficialHKrpg/releases/tag/version-0.3); отдельные изображения/шрифт только upstream.
- LazySelkie: 29 файлов кода/шаблонов/локализации; проект Foundry 10 заброшен. Иконки и шрифты отдельно в upstream.
- LazySelkie-ru: 28 файлов в docs, русская онлайн-документация (создание, черты, Пути, магия, Искусства, бой, путешествия, снаряжение, амулеты, глоссарий, изображения). Только источник для сверки с разрешённым RUS v1.8; не переносить тексты без прав.
- DrinkLemonade: diceroller.py — симулятор боёв; не эталон правил.
- BCDice: только HKRPG Ruby и тестовые примеры; не весь универсальный движок.

## Как получить полные upstream на локальный компьютер
Из корня клонированного uhk_rpg выполнить только по необходимости:

```bash
git submodule update --init -- references/upstream/rose references/upstream/wishtoon
```

Или для остальных конкретных путей из SOURCES.json. Submodule checkout привязан к commit; gitlinks не являются копированием чужого содержимого в публичный репозиторий. Не использовать --remote (неподтверждённое обновление), не запускать upstream установщики/CI и не подключать их к рабочему миру. Не коммитить извлечённые LINK_ONLY данные, сканы, изображения и архивы.

Для LevelDB/ZIP: исследовать копию в отдельной временной директории/мире совместимой версии Foundry, читать документы без изменений источника; учитывать идентификаторы, поля, происхождение, дубли и лицензию. Изучение файловых деревьев не является тестом данных. Для Фарлума фиксировать наблюдаемую структуру, собственное решение и страницы книги; спорные случаи оставлять GM.
