# Activation Recovery — Source-Level Compatibility Findings

Date: 2027-01-01
Target reported by user: Event Horizon Android 1.13.2
Package audited earlier: Voices_of_the_Void_TCL_Expansion_1.13.2_all_factions_boosted.ehmod

## Gate 1 — Establish a known-good container model

Official game source documentation in PavelZinchenko/event-horizon-main (commit fe9cbfb314998922487e2f3b75013de960169da2) documents the current packed format and two legacy paths:

- V8+ authenticated envelope: magic 0xDADABA5E, version 1, 384-byte RSA-OAEP-wrapped AES key, 12-byte nonce, 16-byte GCM tag, then ciphertext.
- Legacy headered: magic 0xDA7ABA5E and old XOR loader.
- Legacy headerless: older loader selected when no known magic is present.

Therefore, a legacy file is not invalid merely because it is not V8+. The game source docs explicitly say both legacy paths remain recognized. This does not prove the audited package is accepted by the exact Android 1.13.2 binary; it removes the unsupported assumption that legacy format alone explains the fallback.

## Gate 2 — Check database version and initialization

The game database documentation says:
- Packed mod version is read from the packed header.
- A folder mod reads the first DatabaseSettings record; if absent, it is treated as database version 1.0.
- The current source tree's schema is database 1.8 (this is database schema version, not the app's 1.13.2 version).
- A version outside the supported migration range is rejected.
- If DatabaseSettings.UnloadOriginalDatabase is true, the built-in catalog is not loaded; the mod must then contain every required record.
- A mod should include a current DatabaseSettings record. If it does not, migrations run from 1.0.
- Settings records should be copied whole before changing one field.

The earlier package audit found global settings (ItemType 100) and starting-game settings (ItemType 101), but did not publish the exact DatabaseSettings JSON contents or prove all settings are schema-compatible. Do not infer that this gate passed solely from the presence of ItemType 100.

## Gate 3 — Verify record loading and references

The official database docs state that generated loader validation of notnull and object_list references can throw and stop loading. Ordinary missing references may become null. JSON entries that fail parsing may be logged and skipped. Startup validation of ship builds, satellite layouts and technology dependencies logs errors for editable databases.

The earlier structural audit established:
- 1,630 JSON records parsed by the independent audit parser.
- 22 factions, including the 12 expansion factions.
- 112 ships and 210 ship builds.
- All 210 ship-build-to-ship references resolved.
- 226 embedded image records.
- No duplicate IDs in the inspected ItemType groups.

These checks do not cover every generated schema constraint, notnull/object_list relationship, faction/technology dependency, image-name lookup, or startup settings interaction.

## Gate 4 — Build a separate candidate

Status: BLOCKED — source binary is not present in the current working files. The audit records its SHA-256 as:
47b68f99a6e83bd247b21bb470598c36d256030948e4bc0bc62b714aed86cd92
and size as 21,102,329 bytes, but a hash and audit report cannot reconstruct the original encrypted binary or its complete record payload.

No output file should be fabricated from the audit counts. The original must remain untouched. A candidate can only be built after the exact source .ehmod or its complete decoded extraction (all records and assets, plus metadata/version fields) is available.

## Gate 5 — Validate candidate

Status: NOT RUN — no candidate exists.

Required validation:
1. Verify exact source bytes against the recorded SHA-256.
2. Classify envelope by magic and decode with the matching official format.
3. Verify decompression, metadata, record stream terminator and every entry length.
4. Parse every JSON record against the target schema, not just generic JSON syntax.
5. Check duplicate IDs, notnull/object_list references, settings records, image/localization/audio names, faction ownership, technology dependencies, ship builds and weapon/barrel compatibility.
6. Repack using a verified serializer and verify round-trip equality of records/assets.
7. Leave Android runtime activation to the user; no emulator test is claimed.

## Current conclusion

The source-level investigation now confirms that legacy containers are still supported by the documented game loader, and identifies DatabaseSettings/version/migration and generated reference validation as higher-value investigation targets than blindly converting to V8.

The exact package binary is not currently mounted or available through the current file library. Therefore no safe repaired .ehmod can be produced in this run. Do not claim a fixed download or successful activation until Gates 4 and 5 have actually passed.
