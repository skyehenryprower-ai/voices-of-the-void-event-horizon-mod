# GPT Handoff — Event Horizon: Space RPG Mod

## Project
- Repository: https://github.com/skyehenryprower-ai/voices-of-the-void-event-horizon-mod
- Game: Event Horizon: Space RPG
- Target: 1.13.2
- User plays on Android and performs in-game testing. Never claim it passed unless the user reports it.

## Source archive and prior build
- Original user-supplied file: `retromod`.
- Legacy format: XOR stream + zlib payload.
- Previously decoded source: `retromod_unpacked.bin`.
- Original archive contained 1,493 JSON records, 226 images, and 10 ItemType 14 faction records.
- Prior compiled faction-only build added IDs 720001–720012, preserving original records and assets.
- Prior rebuilt database: 1,505 JSON records, 226 images, and 22 factions.
- Prior structural round-trip validation passed; SHA-256: `a36642bc8a93019b8c52c8c8c824d6f41bdbfeed67eead6d4cafc61245316239`.
- Previous binary attachment exists in the earlier conversation; it is not uploaded as a GitHub release asset.
- In-game testing has NOT been performed.

## New ship and technology blueprint
See [SHIP_TECH_BLUEPRINT.md](SHIP_TECH_BLUEPRINT.md).
- Defines three planned hull roles for each of the 12 factions.
- T.C.L. Black Fly is planned as a starter scout.
- Defines non-weapon technology progressions: engines, power systems, shields, sensors, repair, navigation, cargo, and structural upgrades.
- Contains schema validation gates and record-type mapping.

## Important unresolved starter decision
Do not edit ItemType 101 `StartingShipBuilds` until the user confirms whether Black Fly should be an additional selectable starter or replace an existing starter. It can still be added to the T.C.L. fleet roster separately.

## Technical boundaries
- Ship hulls: ItemType 6.
- Ship builds: ItemType 8.
- Equipment: ItemType 1/2.
- Technology unlocks: ItemType 10.
- Encounter fleet compositions: ItemType 18.
- Global starting setup: ItemType 101.
- Verify every field, ID, dependency, component, hull, and image reference against the actual 1.13.2 source database before writing records.
- Preserve original content and validate the rebuilt archive by independently decoding it.
- The original archive and extracted database were not present in the current continuation workspace, so no database-dependent records were fabricated.
- User performs final in-game tests; never claim they passed without confirmation.
