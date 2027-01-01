# Event Horizon: Space RPG — T.C.L. & Species Expansion

Target: **Event Horizon: Space RPG 1.13.2**

## Latest uploaded package

The latest user-supplied package, `Voices_of_the_Void_TCL_Expansion_1.13.2_all_factions_boosted.ehmod`, was decoded successfully using the legacy XOR-obfuscated zlib container format.

- Stored mod name: `Voices of the Void - TCL Expansion`
- Stored GUID: `facb1cfe-e645-40bb-afc7-f3a261b51154`
- 1,856 total records: 1,630 JSON records and 226 embedded image assets
- 22 faction records: 10 existing plus 12 expansion factions
- 112 ship records and 210 ship-build records
- 281 component records and 313 technology records

All JSON records parsed successfully. No duplicate IDs were found within the inspected record types, and every ship-build record points to a ship record in this package. Each of the 12 expansion factions has one ship and one ship-build record. The Giygas entry has no faction-owned component or technology records in this upload.

See **[LATEST_UPLOAD_AUDIT.md](LATEST_UPLOAD_AUDIT.md)** for the detailed audit and its limitations.

The community extractor source identifies three container parser branches (V8+, legacy with header, and legacy without header). This narrows the format investigation but does not prove which branches the exact Android 1.13.2 loader accepts. See **[EXTRACTOR_FORMAT_FINDINGS.md](EXTRACTOR_FORMAT_FINDINGS.md)** and **[FIVE_GATE_RECOVERY_STATUS.md](FIVE_GATE_RECOVERY_STATUS.md)**.

## Expansion factions

The package contains these 12 expansion factions, IDs 720001–720012:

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

## Repository validation

The GitHub Actions workflow checks the standalone faction JSON source fragments. Its first run completed successfully; see **[VALIDATION_STATUS.md](VALIDATION_STATUS.md)**.

The latest package audit confirms successful container decoding and JSON parsing. It does not prove that every game-level reference is valid or that Event Horizon accepts the package at runtime.

## Activation issue

The reported issue is that the game registers the mod and begins loading, then returns to the default game configuration. The archive itself is readable and its JSON records parse, so the cause may be a game-level database reference or initialization incompatibility rather than basic file corruption.

The activation cause is **not yet confirmed**. Public compiler/editor source shows a newer AES-GCM envelope than the legacy XOR/zlib envelope identified in the uploaded package; this is a compatibility risk, not proof of the cause. Exact 1.13.2 loader support remains unverified. No in-game success is claimed. Android runtime testing remains with the user.
