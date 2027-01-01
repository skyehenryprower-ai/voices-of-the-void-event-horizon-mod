#!/usr/bin/env python3
"""Validate the lightweight faction source patch and its manifest.

This checks source fragments only. It does not build or validate an .ehmod.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FACTIONS = ROOT / "FactionExpansion"
EXPECTED_IDS = set(range(720001, 720013))
errors = []
seen = set()
names = set()
files = sorted(p for p in FACTIONS.glob("*.json") if p.name != "manifest.json")

def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.name}: invalid JSON: {exc}")
        return None

manifest_path = FACTIONS / "manifest.json"
manifest = load_json(manifest_path) if manifest_path.exists() else None
if not manifest_path.exists():
    errors.append("FactionExpansion/manifest.json: missing")
elif isinstance(manifest, dict):
    if manifest.get("target") != "Event Horizon: Space RPG 1.13.2":
        errors.append("manifest: unexpected or missing target")
    if manifest.get("kind") != "Faction-only JSON patch":
        errors.append("manifest: kind must identify a faction-only JSON patch")
    if manifest.get("added_factions") != len(EXPECTED_IDS):
        errors.append(f"manifest: added_factions must be {len(EXPECTED_IDS)}")
    manifest_ids = manifest.get("faction_ids")
    if not isinstance(manifest_ids, list) or any(type(x) is not int for x in manifest_ids):
        errors.append("manifest: faction_ids must be an integer array")
    elif len(manifest_ids) != len(set(manifest_ids)) or set(manifest_ids) != EXPECTED_IDS:
        errors.append("manifest: faction_ids must contain each expected ID exactly once")

for path in files:
    data = load_json(path)
    if data is None:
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
    if type(ident) is not int:
        errors.append(f"{path.name}: Id must be an integer")
    elif ident in seen:
        errors.append(f"{path.name}: duplicate faction Id {ident}")
    else:
        seen.add(ident)
    name = data.get("Name")
    if not isinstance(name, str) or not name.strip():
        errors.append(f"{path.name}: Name must be a non-empty string")
    elif name in names:
        errors.append(f"{path.name}: duplicate faction Name {name!r}")
    else:
        names.add(name)
    color = data.get("Color")
    if not isinstance(color, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", color):
        errors.append(f"{path.name}: Color must be a #RRGGBB hex value")

if len(files) != len(EXPECTED_IDS):
    errors.append(f"Expected {len(EXPECTED_IDS)} faction files; found {len(files)}")
if seen != EXPECTED_IDS:
    errors.append(f"Faction IDs differ from expected set: found {sorted(seen)}")

if errors:
    print("Faction source validation FAILED:")
    for error in errors:
        print(f" - {error}")
    raise SystemExit(1)

print(f"Validated manifest and {len(files)} faction JSON source fragments.")
print("IDs 720001-720012 are unique; names and #RRGGBB colors are valid.")
print("NOTE: This is not a compiled-package or in-game activation test.")
