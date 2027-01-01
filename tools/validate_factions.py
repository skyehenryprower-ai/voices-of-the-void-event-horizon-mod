#!/usr/bin/env python3
"""Validate the lightweight faction JSON definitions in FactionExpansion.

This checks source fragments only. It does not build or validate an .ehmod.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FACTIONS = ROOT / "FactionExpansion"
EXPECTED_IDS = set(range(720001, 720013))
errors = []
seen = set()
files = sorted(FACTIONS.glob("*.json"))
files = [p for p in files if p.name != "manifest.json"]

for path in files:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.name}: invalid JSON: {exc}")
        continue
    if not isinstance(data, dict):
        errors.append(f"{path.name}: expected one JSON object")
        continue
    for key in ("ItemType", "Id", "Name", "Color"):
        if key not in data:
            errors.append(f"{path.name}: missing {key}")
    if data.get("ItemType") != 14:
        errors.append(f"{path.name}: ItemType must be 14")
    ident = data.get("Id")
    if not isinstance(ident, int):
        errors.append(f"{path.name}: Id must be an integer")
    elif ident in seen:
        errors.append(f"{path.name}: duplicate faction Id {ident}")
    else:
        seen.add(ident)
    if not isinstance(data.get("Name"), str) or not data.get("Name", "").strip():
        errors.append(f"{path.name}: Name must be a non-empty string")
    if not isinstance(data.get("Color"), str) or not data.get("Color", "").strip():
        errors.append(f"{path.name}: Color must be a non-empty string")

if seen != EXPECTED_IDS:
    errors.append(f"Faction IDs differ from expected set: found {sorted(seen)}")

if errors:
    print("Faction source validation FAILED:")
    for error in errors:
        print(f" - {error}")
    raise SystemExit(1)

print(f"Validated {len(files)} faction JSON source fragments; IDs 720001-720012 are unique.")
print("NOTE: This is not a compiled-package or in-game activation test.")
