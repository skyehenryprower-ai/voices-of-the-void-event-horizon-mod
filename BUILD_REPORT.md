# Build Report — T.C.L. Faction Expansion

## Target
Event Horizon: Space RPG 1.13.2. Source archive: user-supplied `retromod`.

## Source inspection
- Earlier work decoded the original legacy archive using its XOR-stream and zlib format.
- It contained 1,493 JSON records, 226 image assets, and 10 original ItemType 14 faction records.
- Original content was preserved in the faction build.

## Compiled faction mod
- Added 12 ItemType 14 faction records, IDs 720001–720012.
- Preserved all 1,493 original JSON records and all 226 original images.
- Rebuilt total: 1,505 JSON records, 226 images, and 22 faction records.
- Output: `Voices_of_the_Void_TCL_Expansion_1.13.2.ehmod`.
- Legacy archive format: serialized database, zlib compression, XOR stream, and trailing terminator.
- SHA-256: `a36642bc8a93019b8c52c8c8c824d6f41bdbfeed67eead6d4cafc61245316239`.

## Structural validation
- Earlier independent decode/decompress round-trip matched the source payload.
- All 1,505 JSON records parsed.
- 22 faction records and no duplicate faction IDs were confirmed.
- All 226 original images were retained.

## New design work
Added [SHIP_TECH_BLUEPRINT.md](SHIP_TECH_BLUEPRINT.md), defining:
- Three planned ship roles for every faction (36 planned hull concepts).
- T.C.L. Black Fly as a starter-scout concept.
- Twelve faction-specific non-weapon technology progressions focused on propulsion, power, shields, sensors, repair, navigation, cargo, and structural systems.
- Required validation gates for ItemType 6 hulls, ItemType 8 builds, ItemType 1/2 equipment, ItemType 10 unlocks, ItemType 18 encounter fleets, and ItemType 101 starting setup.

## Not implemented in this continuation
- No new ship hull, build, equipment, technology, encounter, or starting-setup records were compiled.
- No custom art assets were integrated.
- No in-game loading or encounter test was performed.
- The original archive and extracted database were not present in the current working container. The database-dependent implementation was therefore paused rather than fabricating record fields, IDs, or image references.

## Artifact status
The previous compiled faction-only `.ehmod` was attached in the original ChatGPT conversation. No binary release asset is uploaded to GitHub. In-game testing remains outstanding.
