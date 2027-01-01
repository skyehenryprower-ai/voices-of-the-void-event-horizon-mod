# Source Archive Audit — RetroMod

Audit date: 2027-01-01  
Target game version: Event Horizon 1.13.2  
Supplied source filename: `retromod`

## Archive identification

The source uses the game's legacy XOR-obfuscated zlib container, not ZIP and not the newer encrypted V8 container. The legacy decoder logic was cross-checked against the public Event Horizon Mod Extractor implementation.

- Source size: 21,084,965 bytes
- Source SHA-256: `d53ef75f90685afb334fc755aee9a60170a832bd687e5fe5e9613266c669ad15`
- Decoded payload: 23,630,533 bytes
- Mod name: `RetroMod`
- Original GUID: `e52750e3-654b-4c15-9d45-39006ffe8e52`
- Records recovered: 1,719
- JSON records: 1,493 (all parsed successfully)
- Embedded image records: 226
- Unknown record types: 0

A working extraction was created as `RetroMod_extracted_source_audit.zip` in the current ChatGPT conversation. It contains the decoded JSON records, original embedded image files, and a manifest. The original source archive was not modified.

## ItemType inventory

| ItemType | Records | Observed role |
|---:|---:|---|
| 1 | 247 | Components |
| 2 | 10 | Devices |
| 3 | 168 | Weapon definitions |
| 4 | 122 | Ammunition / projectile definitions |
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

The source contains 10 ItemType 14 factions:
- Armada of Annihilation — 15334
- BloodClan — 101
- Bydo Empire — 106
- DonPachi Corp — 2043
- Galactic Defence Force — 140
- Infinate Chaos — 5055
- Thunder AI Terminators — 17
- Thunder AI Scout Squadren — 18
- Thunder AI Drone Force — 19
- Thunder AI Raider Squadren — 20

## Confirmed record shapes

### Faction — ItemType 14

The observed fields are `ItemType`, `Id`, `Name`, `Color`, and optional `HomeStarDistance` / `WanderingShipsDistance`. Existing faction records do not expose diplomacy relations or a named home-star field.

### Ship — ItemType 6

Observed fields include `Id`, `Name`, `Faction`, `ShipCategory`, `SizeClass`, `IconImage`, `ModelImage`, `ModelScale`, engine placement/color/size, resistance values, `Layout`, `Barrels`, and `BuiltinDevices`.

### Component — ItemType 1

Observed fields include `Id`, `Name`, `Faction`, `Level`, `DisplayCategory`, `ComponentStatsId`, `CellType`, weapon/ammunition references, icon/color, and possible modifications.

### Ship build — ItemType 8

Observed fields include `Id`, `ShipId`, `BuildFaction`, `DifficultyClass`, `Components`, and optional availability flags. Component entries carry component IDs, grid positions, barrel IDs, quality/modification, and lock/key-binding settings.

### Technology — ItemType 10

Observed fields include `Id`, `ItemId`, `Faction`, `Price`, `Dependencies`, optional `Type`, and optional flags. The `ItemId` must refer to a supported game record of the corresponding type.

## Important integration findings

- The proposed new faction IDs 720001–720012 do not collide with the 10 existing ItemType 14 faction IDs.
- The archive has no native ItemType 14 diplomacy or explicit named home-star property in the observed faction records. The requested T.C.L. alliances, Urth and Bydo Citadel placement therefore need a separately verified game mechanism; they cannot be implemented by adding guessed fields to ItemType 14.
- Ship records use image-name references. Most referenced images are present in the archive; three references in existing ship records are not embedded in this mod and may rely on base-game assets. Preserve them unless verified otherwise.
- Existing ship-build records reference some component IDs not defined in this mod. Those may be base-game dependencies; they must not be removed or treated as broken without checking the game's base database.
- The archive contains existing weapons, ammunition, devices, ship builds, effects and image assets that can be reused as templates. New records must use collision-free IDs and validated references.

## Serialization / validation status

The legacy container's decode procedure is identified. A test repack of the unchanged decoded payload, using zlib plus the matching XOR stream, was decoded again byte-for-byte to the same 23,630,533-byte payload. This confirms the reconstructed legacy transform round-trips through the extractor logic.

This is **not** proof that the game accepts a modified package. No edited archive has been installed or tested in-game. A rebuilt package still needs structural/reference validation and user-side Android testing.

## Next integration sequence

1. Keep the original GUID and all existing records/assets.
2. Add the 12 faction definitions with only fields confirmed by ItemType 14 templates.
3. Add faction-owned ship, component, weapon, ammunition and technology records using the actual templates above.
4. Add ship builds with valid component and barrel references; use existing game assets or create correctly formatted image assets.
5. Investigate the separate relations, quest/encounter, starting-settings and other supported records for diplomacy, home-star placement, campaign selection and Giygas encounter behavior.
6. Rebuild and re-decode the archive, then validate record counts, unique IDs, asset references and cross-record links.
7. Only then package a candidate `.ehmod` and upload a verified release. Android in-game testing remains the user's responsibility.
