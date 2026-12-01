#!/usr/bin/env python3
"""Импорт программных компонентов из официального release dnd5e 5.3.3.

Ничего из tokens/, icons/, ui/, fonts/, packs/ или игровых локализаций не копируется.
Программа не превращает код D&D в HKRPG: это изолированный эталон для поэтапного портирования.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

EXPECTED = {
  "dnd5e.mjs": "79ca2c817017a27c2fcea11d53d4b2a1b0238fe72e5597dde14197a629e77c4f",
  "dnd5e-compiled.mjs.map": "146bdf5ca764df2db6520b0f81e9fcea40278cd53325fd8fcbfb0f0bd0b049b1",
  "dnd5e.css": "4084113aa89aea6880cd9da14d472bdb47edca6356f991a0dc4f0127b6761f17",
  "LICENSE.txt": "bd846b9ef9f17198de6278678eb2e848734141182dc193e9c7bcff3985fe2b26",
  "system.json": "b49e9ca38efacfb1e98761fb59d47b6f4b8709d92653a31dd6434e16677c7e0e"
}
EXPECTED_SOURCE_COUNT = 350
EXPECTED_TEMPLATES = 284
UPSTREAM = "https://github.com/foundryvtt/dnd5e/releases/tag/release-5.3.3"
USER_ZIP_SHA256 = "6e79a2652822a7db0e2553d02345e8c4416fb5587d04652bab10a999b4e72d07"

def sha(blob):
    return hashlib.sha256(blob).hexdigest()

def write(root, relative, data):
    parts = PurePosixPath(relative).parts
    if not parts or any(part in ("..", ".", "") for part in parts):
        raise ValueError(f"Unsafe path: {relative}")
    destination = root.joinpath(*parts)
    if not destination.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Path escape: {relative}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path)
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    root = args.root.resolve()
    target = root / "vendor" / "dnd5e"
    with ZipFile(args.archive) as z:
        names = set(z.namelist())
        prefixes = sorted({
            name[:-len("dnd5e.mjs")]
            for name in names
            if name.endswith("dnd5e.mjs") and name.count("/") <= 2
        })
        if len(prefixes) != 1:
            raise RuntimeError(f"Cannot identify one release root: {prefixes}")
        prefix = prefixes[0]
        print(f"Detected release root: {prefix!r}")
        for name, fingerprint in EXPECTED.items():
            archive_path = prefix + name
            if archive_path not in names:
                raise RuntimeError(f"Required file missing: {archive_path}")
            actual = sha(z.read(archive_path))
            if actual != fingerprint:
                raise RuntimeError(f"Source mismatch for {name}: {actual}, expected {fingerprint}")

        for name in ("dnd5e.mjs", "dnd5e.css", "LICENSE.txt", "system.json"):
            destination = "original-system.json" if name == "system.json" else name
            write(target, destination, z.read(prefix + name))

        map_data = json.loads(z.read(prefix + "dnd5e-compiled.mjs.map"))
        sources = map_data.get("sources", [])
        content = map_data.get("sourcesContent", [])
        if len(sources) != EXPECTED_SOURCE_COUNT or len(content) != EXPECTED_SOURCE_COUNT:
            raise RuntimeError(f"Expected {EXPECTED_SOURCE_COUNT} source modules")
        if len(sources) != len(set(sources)):
            raise RuntimeError("Duplicate source path")
        for path, code in zip(sources, content):
            if not path.startswith("module/") and path != "dnd5e.mjs":
                raise RuntimeError(f"Unexpected source path: {path}")
            if not isinstance(code, str):
                raise RuntimeError(f"Missing source for {path}")
            write(target / "source", path, code.encode("utf-8"))

        templates = [
            name for name in sorted(names)
            if name.startswith(prefix + "templates/") and name.endswith(".hbs")
        ]
        if len(templates) != EXPECTED_TEMPLATES:
            raise RuntimeError(f"Expected {EXPECTED_TEMPLATES} templates, got {len(templates)}")
        for name in templates:
            write(target / "templates", name.removeprefix(prefix + "templates/"), z.read(name))

    index = {
        "upstreamRelease": UPSTREAM,
        "upstreamVersion": "5.3.3",
        "userSuppliedZipSha256": USER_ZIP_SHA256,
        "coreFilesSha256": EXPECTED,
        "sourceModules": len(sources),
        "handlebarsTemplates": len(templates),
        "imported": ["MIT JavaScript", "recovered source modules", "Handlebars templates", "stylesheet", "license", "original system manifest (reference only)"],
        "excluded": ["tokens", "icons", "ui", "fonts", "packs", "localizations", "SRD compendium game material"],
        "runtimeStatus": "REFERENCE_ONLY_NOT_HKRPG"
    }
    write(target, "PROVENANCE.json", (json.dumps(index, ensure_ascii=False, indent=2) + "\n").encode())
    write(target, "README.md", (
        "# dnd5e 5.3.3 — эталон кода, не готовая игровая система\n\n"
        "Исходник: " + UPSTREAM + "\n\n"
        "Программный код: MIT, полный текст в LICENSE.txt.\n"
        "Модули восстановлены из sourcesContent, взятого из sourcemap релиза.\n"
        "Материалы с ограниченной лицензией, игровые компендиумы, изображения, токены и шрифты НЕ импортируются.\n"
        "Пути и API D&D оставлены без изменений для последующего анализируемого переноса.\n"
        "Нельзя объявлять этот каталог рабочим HKRPG, включать его в дистрибутив до адаптации и тестов.\n"
    ).encode())
    state_path = root / "docs" / "PROJECT_STATE.json"
    if not state_path.exists():
        raise RuntimeError("Missing canonical project state")
    state = json.loads(state_path.read_text(encoding="utf-8"))
    if state.get("activeStage") != "S00" or state.get("status") != "IN_PROGRESS":
        raise RuntimeError("Only S00 may import vendor baseline")
    state["completedStages"] = ["S00"]
    state["activeStage"] = "S01"
    state["status"] = "NOT_STARTED"
    state["lastEvidence"] = "vendor/dnd5e/PROVENANCE.json; 350 modules, 284 HBS, 5 SHA-256 checks"
    state["vendorRuntime"] = "REFERENCE_ONLY_NOT_HKRPG"
    state["foundryE2E"] = "NOT_RUN"
    write(root, "docs/PROJECT_STATE.json", (json.dumps(state, ensure_ascii=False, indent=2) + "\n").encode())
    print(f"Imported MIT reference: {len(sources)} source modules; {len(templates)} templates")
    print("S00 DONE; S01 NOT_STARTED; Foundry E2E NOT_RUN")

if __name__ == "__main__":
    main()
