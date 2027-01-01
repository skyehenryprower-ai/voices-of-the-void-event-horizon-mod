# Build Report — Source Archive Audit

Audit date: **2027-01-01**  
Target: **Event Horizon: Space RPG 1.13.2**

## Source archive recovered

The user supplied `retromod` and the legacy archive format has now been identified. It is the game's legacy XOR-obfuscated zlib container, not ZIP and not the newer encrypted V8 format.

- Source size: **21,084,965 bytes**
- Source SHA-256: `d53ef75f90685afb334fc755aee9a60170a832bd687e5fe5e9613266c669ad15`
- Mod name: **RetroMod**
- Original GUID: `e52750e3-654b-4c15-9d45-39006ffe8e52`
- Decoded payload: **23,630,533 bytes**
- Records recovered: **1,719**
- JSON records: **1,493**, all parsed successfully
- Embedded images: **226**
- Unknown record types: **0**

A structured extraction was created in the conversation as `RetroMod_extracted_source_audit.zip`, preserving all decoded JSON records and embedded image assets. The original `retromod` file was not modified.

## Confirmed content inventory

| ItemType | Records | Observed role |
|---:|---:|---|
| 1 | 247 | Components |
| 2 | 10 | Devices |
| 3 | 168 | Weapon definitions |
| 4 | 122 | Ammunition / projectiles |
| 5 | 11 | Drone / launchable device definitions |
| 6 | 100 | Ships |
| 7 | 23 | Satellites |
| 8 | 198 | Ship builds |
| 9 | 28 | Satellite builds |
| 10 | 268 | Technology unlocks |
| 11 | 32 | Component statistics |
| 14 | 10 | Factions |
| 15 | 12 | Quest / mission-style records |
| 16 | 6 | Loot records |
| 18 | 6 | Encounter / ship-selection records |
| 19 | 1 | Relations record |
| 25 | 170 | Effect / behavior records |
| 26 | 24 | Effect element records |
| 27 | 55 | Visual / image effect records |
| 100 | 1 | Global settings |
| 101 | 1 | Starting-game settings |

## Serialization validation

The legacy decode algorithm was reconstructed and applied to the source. An unchanged-payload repack test using zlib and the matching XOR stream was decoded again byte-for-byte to the original 23,630,533-byte payload.

This confirms the container transform round-trips through the extractor logic. It does **not** prove that a modified archive is accepted by the game; no edited build has been installed or tested in-game.

## Integration findings

- The original GUID and all source records/assets are identified and must be preserved.
- The archive contains 10 existing factions, 100 ships, 198 ship builds, 247 components, 268 technology unlocks and existing weapon/effect records.
- The proposed faction IDs 720001–720012 do not collide with existing ItemType 14 faction IDs.
- Existing ItemType 14 records expose Name, Color, HomeStarDistance and WanderingShipsDistance. They do not expose a diplomacy matrix or named home-star property.
- Ship records use explicit image-name references. Three current ship image references are not embedded in this mod and may be base-game assets.
- Some ship builds reference components not defined inside this mod; these may be base-game components and need base-database verification rather than deletion.

Detailed record templates and integration notes are in `SOURCE_ARCHIVE_AUDIT.md`.

## Current status

| Check | Status |
|---|---|
| Source archive received | PASS |
| Legacy container format identified | PASS |
| Original mod name and GUID recovered | PASS |
| All 1,719 records decoded | PASS |
| All 1,493 JSON records parsed | PASS |
| 226 embedded images recovered | PASS |
| Unchanged-payload repack / decode round-trip | PASS |
| New faction IDs checked against current faction IDs | PASS |
| Full 12-faction fleet integration | NOT YET BUILT |
| Diplomacy / home-star / campaign selection mechanism verified | NOT YET |
| Modified archive accepted by game | NOT TESTED |
| Final installable `.ehmod` release | NOT YET BUILT |
| Android in-game test | USER TEST PENDING |

## Next work

Use the recovered ItemType templates to add faction-owned ships, components, weapons, ammunition, ship builds and technology unlocks while preserving existing records/assets and the original GUID. Investigate separate relations, quest/encounter and starting-settings records before implementing diplomacy, Urth / Bydo Citadel placement, campaign selection and the Giygas encounter. Rebuild, re-decode and validate references before publishing a candidate package.

The user performs Android in-game testing; never report it as passed without their confirmation.
