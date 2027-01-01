# GPT Handoff — Voices of the Void / Event Horizon Expansion

## Project identity
- Repository: https://github.com/skyehenryprower-ai/voices-of-the-void-event-horizon-mod
- Target: **Event Horizon: Space RPG 1.13.2**
- User plays on Android and performs in-game testing. Never claim a runtime test passed unless the user reports it.
- The user supplied the original-named file `retromod`. It has now been decoded successfully using the game's legacy XOR-obfuscated zlib container format.
- Source size: 21,084,965 bytes; SHA-256: `d53ef75f90685afb334fc755aee9a60170a832bd687e5fe5e9613266c669ad15`.
- Recovered mod name: `RetroMod`.
- Original GUID: `e52750e3-654b-4c15-9d45-39006ffe8e52`.
- Decoded payload: 23,630,533 bytes.
- Recovered 1,719 records: 1,493 JSON records (all parsed) and 226 embedded images.
- A structured extraction ZIP named `RetroMod_extracted_source_audit.zip` was created in the conversation. The original source archive was not modified.
- The unchanged-payload repack/decode round-trip succeeded byte-for-byte through the reconstructed legacy transform. This does not prove a modified package is accepted by the game.

## Verified source inventory
The source archive has:
- 10 ItemType 14 faction records;
- 100 ItemType 6 ships;
- 198 ItemType 8 ship builds;
- 247 ItemType 1 components;
- 268 ItemType 10 technology unlocks;
- 168 ItemType 3 weapon definitions;
- 122 ItemType 4 ammunition/projectile definitions;
- 10 ItemType 2 devices;
- 11 ItemType 5 drone/launchable device definitions;
- 23 satellites and 28 satellite builds;
- existing quest/mission-style, loot, encounter/ship-selection, relations, settings and effect records;
- 226 embedded images.

See `SOURCE_ARCHIVE_AUDIT.md` for full ItemType counts and record field templates.

## Current source factions
1. Armada of Annihilation — 15334
2. BloodClan — 101
3. Bydo Empire — 106
4. DonPachi Corp — 2043
5. Galactic Defence Force — 140
6. Infinate Chaos — 5055
7. Thunder AI Terminators — 17
8. Thunder AI Scout Squadren — 18
9. Thunder AI Drone Force — 19
10. Thunder AI Raider Squadren — 20

The proposed expansion faction IDs 720001–720012 do not collide with those existing ItemType 14 faction IDs.

## Actual record structures observed
- ItemType 14 faction: `ItemType`, `Id`, `Name`, `Color`, optional `HomeStarDistance`, optional `WanderingShipsDistance`.
- ItemType 6 ship: `Id`, `Name`, `Faction`, `ShipCategory`, `SizeClass`, `IconImage`, `ModelImage`, `ModelScale`, engine fields, resistances, `Layout`, `Barrels`, `BuiltinDevices`.
- ItemType 1 component: `Id`, `Name`, `Faction`, `Level`, `DisplayCategory`, `ComponentStatsId`, `CellType`, weapon/ammunition references, icon/color and possible modifications.
- ItemType 8 ship build: `Id`, `ShipId`, `BuildFaction`, `DifficultyClass`, `Components`, optional availability flags.
- ItemType 10 technology: `Id`, `ItemId`, `Faction`, `Price`, `Dependencies`, optional `Type` and flags.

## Important integration findings
- ItemType 14 records in this source do not expose a diplomacy matrix or a named home-star property. Do not add guessed fields. Investigate the separate ItemType 19 relations record, ItemType 101 starting-game settings, ItemType 15 mission/quest records, ItemType 18 encounter/ship-selection records and other supported settings to find actual mechanisms.
- Ship records use image-name references. Three current ship image references are not embedded in this mod and may be base-game assets; preserve unless verified otherwise.
- Some existing ship builds reference components not defined in this mod. These may be base-game components and must not be removed without checking the base database.
- Existing ships/assets can serve as templates, but new records must use unique IDs, valid component references and valid barrel indexes.
- The archive's legacy serialization can be decoded and unchanged payloads can be repacked and decoded byte-for-byte. A game-accepted modified build is still unverified.

## Design requirements to preserve
- T.C.L. is a defensive industrial rebel faction; dark navy blue/orange palette; home-star lore name **Urth**; reclaimed Bydo-inspired stronghold outside the home system called **Bydo Citadel**.
- T.C.L. should be close allies with Mars People and Kitsune Clans, friendly/peaceful with Dragon Clans, and defensive rather than needlessly aggressive.
- Mars People are squid/octopus-inspired and generally peaceful. Kitsune Clans are fox-inspired. Dragon Clans are peaceful unless threatened.
- Venus Empire is an aggressive biologically themed colonial power.
- Saiyan Empire should feel rugged and early-industrial rather than technologically perfect.
- Freeza Empire is hierarchical and pragmatic; respectful relations can be possible.
- Felegios and Insectoids are requested additional species/factions. Proposed names: **Felegian Star League** and **Chitin Accord**.
- Existing ship named **Hunter** must not be confused with the separate orange Bydo Hunter shop-item concept.
- Requested ship concepts include Black Fly, Space Pyramid, Jaws Dune Eater, Meteor Pod and Bydo Hunter.
- The former Gigas / Universe 2 geometric fleet has been redesigned as a unique Giygas-inspired red cosmic-ghost space-monster encounter: Distant Echo, Red Apparition, Cosmic Distortion and Rift Heart. It should not receive a conventional seven-ship fleet or routine shop inventory. Keep legacy ID 720010 reserved until actual encounter/faction record relationships are confirmed.

## Remaining work
1. Integrate the 12 new ItemType 14 faction records, preserving the original GUID and all 1,719 existing records/assets.
2. Create faction-owned ship, component, weapon, ammunition and technology records using the observed templates and collision-free IDs.
3. Create ship-build records with valid component and barrel references. Reuse verified in-game art or add correctly formatted image assets.
4. Verify actual mechanisms for diplomacy, home-star placement, campaign faction selection, economy and Giygas encounter events; do not invent ItemType fields.
5. Rebuild the legacy archive, decode it again, validate record counts, unique IDs, asset names and cross-record references.
6. Package a candidate `.ehmod`, checksum it, and only publish a GitHub Release after the artifact is created and verified.
7. User performs Android in-game testing. Never claim this has happened without the user's report.

## User workflow constraints
- User wants finished mod work, not a programming tutorial.
- User tests on Android; leave emulator testing to the user.
- Never say “verified in-game” or “fully playable” based only on structural checks.
- Never claim a file was uploaded to GitHub unless a successful upload/release operation is confirmed.
- Preserve the original archive GUID and existing content when rebuilding.
