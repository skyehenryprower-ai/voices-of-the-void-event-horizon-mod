# Five-Gate Activation Recovery Status

Date: 2027-01-01  
Target: Event Horizon: Space RPG 1.13.2 (Android)  
Package: `Voices_of_the_Void_TCL_Expansion_1.13.2_all_factions_boosted.ehmod`

This tracks the activation-recovery work and separates source research from checks that require direct access to the exact uploaded binary or the target Android game loader.

## Task 3 — establish the accepted container format

**Status: BETTER CHARACTERIZED, BUT TARGET LOADER COMPATIBILITY IS STILL UNCONFIRMED.**

New source inspection of the public Event Horizon Mod Extractor implementation identified three parser branches:
- V8+ container: magic `0xDADABA5E`, version 1, wrapped-key/AES-GCM envelope, then zlib decompression;
- legacy headered container: magic `0xDA7ABA5E`, legacy XOR stream, then zlib decompression;
- legacy no-header container: no recognized magic, legacy XOR stream from byte zero, then zlib decompression.

The extractor also documents a type-0 record terminator and record types 1–5. The details and source links are in [EXTRACTOR_FORMAT_FINDINGS.md](EXTRACTOR_FORMAT_FINDINGS.md).

This is stronger evidence than the earlier generic legacy-vs-V8 comparison. It confirms that legacy files are intentionally supported by the community parser and must not be rejected merely for not using V8. It still does not establish which branches the exact Android 1.13.2 loader accepts.

The official editor README documents the Android Mods folder and in-game selection, but not historical container compatibility: https://github.com/PavelZinchenko/EventHorizon-Editor

**Next evidence needed:** inspect the first four bytes of the exact uploaded package and compare the result with a known-good mod for the exact Android 1.13.2 build, or inspect authoritative loader source for that build.

## Task 4 — build a separate recovery candidate

**Status: NOT BUILT.**

No repaired `.ehmod` has been generated. The exact uploaded binary could not be reopened through the current file-content interface, and binary-analysis execution remains unavailable in this session. Therefore the exact package header, serializer version, full record terminator, and any startup settings cannot safely be rechecked here.

The original must remain untouched. A candidate must be created as a separate file using the real serializer/container behavior, not guessed keys, headers, nonces, GUIDs, version fields, or settings.

## Task 5 — validate the candidate

**Status: NOT RUN — no candidate exists.**

A real candidate must pass:
1. container/header classification and structural checks;
2. successful authenticated decode (if V8+) or correct legacy decode, followed by decompression;
3. internal serialization version, record count, and type-0 termination;
4. JSON parsing, unique IDs, and cross-record references;
5. embedded asset references and global/starting settings against a known-good 1.13.2 baseline;
6. separate Android registration and activation test by the user.

The existing GitHub Actions faction-source workflow validates only the 12 standalone faction JSON fragments. It does not compile or validate an `.ehmod` package and does not launch the game.

## Current result

Task 3 has advanced: the public extractor source now documents the exact legacy header/no-header and V8 parser branches. Exact Android 1.13.2 loader acceptance remains unproven. Tasks 4 and 5 remain blocked because there is no safe binary candidate to build or validate.

No fixed download, successful conversion, or in-game activation is claimed. The original user upload remains the source of truth; do not ask for a separate `custom.pack`.
