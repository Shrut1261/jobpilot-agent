"""Offline source and bundled-input validation; does not execute model training."""
import ast
import csv
import json
from pathlib import Path
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "source-checks.json").read_text())
checked = 0
for path in root.rglob("*"):
    if not path.is_file() or any(part.startswith(".") for part in path.relative_to(root).parts):
        continue
    if path.suffix == ".py":
        ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
        checked += 1
    elif path.suffix in {".ows", ".twb"}:
        ElementTree.parse(path)
        checked += 1
    elif path.suffix == ".R":
        assert "C:/Users/" not in path.read_text(encoding="utf-8-sig"), f"Personal path: {path}"
for file, required in manifest["bundled_csvs"].items():
    with (root / file).open(encoding=manifest.get("csv_encodings", {}).get(file, "utf-8-sig"), newline="") as handle:
        reader = csv.DictReader(handle)
        assert set(required).issubset(reader.fieldnames or []), f"Unexpected columns: {file}"
        assert next(reader, None) is not None, f"Empty CSV: {file}"
for file in manifest["required_files"]:
    assert (root / file).is_file(), f"Missing file: {file}"
print(f"Source checks passed ({checked} Python/XML files; bundled CSV headers and required files validated).")
