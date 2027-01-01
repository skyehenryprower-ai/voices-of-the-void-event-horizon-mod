# Event Horizon: Space RPG — T.C.L. & Species Expansion

Target: **Event Horizon: Space RPG 1.13.2**

## Repository status

The original-named `retromod` source archive has been decoded using the game's legacy XOR-obfuscated zlib container format. Its original mod name is **RetroMod**, and its original GUID is `e52750e3-654b-4c15-9d45-39006ffe8e52`.

Verified source inventory:
- 1,719 total records;
- 1,493 JSON records, all parsed;
- 226 embedded image assets;
- 10 existing factions;
- 100 ships and 198 ship-build records;
- 247 components and 268 technology unlock records;
- existing weapons, ammunition, devices, encounters, effects, settings and loot records.

The original source file was not modified. A structured extraction ZIP was created in an earlier conversation as `RetroMod_extracted_source_audit.zip`.

See **[SOURCE_ARCHIVE_AUDIT.md](SOURCE_ARCHIVE_AUDIT.md)** for the confirmed record templates, faction inventory and serialization findings. See **[INTEGRATION_PLAN.md](INTEGRATION_PLAN.md)** for the staged integration gates and current blockers.

## Faction expansion

The `FactionExpansion/` directory contains 12 standalone ItemType 14 source definitions, IDs 720001–720012:
- T.C.L.
- Venus Empire
- Mars People
- Kitsune Clans
- Dragon Clans
- Reptilian Houses
- Gray Collective
- Saiyan Empire
- Freeza Empire
- Giygas Rift Entity
- Felegios
- Insectoids

The source archive currently has 10 ItemType 14 factions. The proposed new IDs do not collide with those existing faction IDs. The 12 definitions still need to be integrated with faction-owned ships, equipment, builds and technology records before they form a complete playable expansion.

A GitHub Actions workflow now checks the faction JSON source fragments for valid JSON, required fields, ItemType 14 and unique expected IDs. The first run completed successfully; see **[VALIDATION_STATUS.md](VALIDATION_STATUS.md)** for the recorded result. This is source validation only; it does not compile an `.ehmod` or test game activation.

## Design scope

The design documents describe the requested fleets, ship concepts, weapons, armour, technology progression, encounters, diplomacy, economy and faction lore. The former Gigas / Universe 2 geometric-fleet concept is redesigned as a unique Giygas-inspired red cosmic-ghost encounter, not a conventional fleet or routine shop faction.

## Current known boundary

- The legacy archive decode method is identified and the unchanged-payload repack/decode round-trip succeeded.
- No modified archive has yet been tested in Event Horizon.
- Faction diplomacy, named home-star placement, campaign faction selection and custom encounter integration still need verification against the game's actual record mechanisms.
- Some current ship builds reference components likely supplied by the base game; these must be checked against the base database.
- The final installable `.ehmod` release is not yet built or verified.
- No Android runtime test has been performed.

The user will perform Android in-game testing after a candidate build is produced.

## Activation failure investigation

The current user-reported startup fallback (mod begins loading, then the game returns to the default configuration) is documented in [ACTIVATION_FAILURE_INVESTIGATION.md](ACTIVATION_FAILURE_INVESTIGATION.md). The activation cause is not confirmed. The controlled recovery sequence and exact missing source requirement are documented in [ACTIVATION_FIX_CONTROLLED_RECOVERY.md](ACTIVATION_FIX_CONTROLLED_RECOVERY.md). The original source archive is required for a controlled rebuild; the 12 faction JSON files alone cannot be rebuilt into a valid full mod. No activation fix or in-game success is claimed.
