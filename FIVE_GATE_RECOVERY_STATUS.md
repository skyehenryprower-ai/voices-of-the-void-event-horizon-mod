# Five-Gate Activation Recovery Status

Date: 2027-01-01  
Target: Event Horizon: Space RPG 1.13.2 (Android)  
Package: `Voices_of_the_Void_TCL_Expansion_1.13.2_all_factions_boosted.ehmod`

This is the consolidated result for requested tasks 3, 4 and 5. It distinguishes verified source research from build/runtime work that has not been performed.

## Task 3 — establish the container format accepted by the target build

**Status: PARTIAL — exact 1.13.2 Android loader compatibility is not proven.**

The prior audit of the user's latest package identified a legacy XOR-obfuscated zlib envelope. Public current compiler/editor sources document a different authenticated encrypted envelope. This is a real compatibility difference and a plausible cause of the reported fallback, but it is not proof that the target Android 1.13.2 loader rejects the legacy envelope.

New source checks:
- The official EventHorizon Editor README says compiled mods are placed in the Android `Android/data/com.ZipasGames.EventHorizon/files/Mods` directory and selected in game settings. It does not document which historical container versions the 1.13.2 Android loader accepts: https://github.com/PavelZinchenko/EventHorizon-Editor
- The community Mod Extractor says its parsing logic is based on `eh_compiler`, DatabaseCodeGenerator and EventHorizon-Editor, and can unpack mods for inspection. This supports using it as an inspection reference, not as proof of successful game activation: https://github.com/TheSodaSoda/Event-Horizon-Mod-Extractor
- A recent community report describes one different mod failing on Android 1.13.2 build 1819 while working on 1.13.0. This is anecdotal and concerns another mod; it only reinforces that Android/version-specific compatibility should be tested rather than assumed: https://itch.io/post/18104170

**Conclusion:** do not convert the package by guessing. The exact loader acceptance needs either loader-source evidence for the exact release or a controlled comparison against a known-good mod made for Android 1.13.2.

## Task 4 — build a separate recovery candidate

**Status: NOT BUILT.**

No repaired `.ehmod` was generated. The uploaded binary could not be re-opened through the current file-content interface, and binary-analysis execution is temporarily unavailable in this session. Therefore there is no safe way in this pass to inspect the exact header/key envelope and regenerate a valid authenticated package.

The original package must remain untouched. A future candidate must be created as a separate file and must use the actual format/key/serialization behavior established from the target toolchain. Do not invent a header, encryption key, nonce, GUID, serialization version, or startup record values.

## Task 5 — validate the candidate

**Status: NOT RUN — blocked because no candidate exists.**

When a real candidate is available, the validation gate must check:
1. container header and envelope structure;
2. successful authenticated decode and decompression;
3. serialization version, record count, and terminator;
4. JSON parsing, unique IDs, and cross-record references;
5. image/asset references and startup/global settings against a known-good 1.13.2 baseline;
6. Android mod registration and activation, tested separately in the game.

The repository's existing faction JSON workflow only validates source fragments. It does not compile an `.ehmod`, validate every package reference, or launch the Android game.

## Current result

Task 3 has advanced through source research, but exact target-loader compatibility remains unconfirmed. Tasks 4 and 5 cannot honestly be marked complete: no candidate exists, so no candidate validation or game activation test has occurred. No fixed download is being published in this update.

The next required input for a real build is renewed access to the exact uploaded `.ehmod` bytes and an available binary-analysis/build environment, plus a known-good Android 1.13.2 mod or authoritative loader-format evidence. The user's original file remains the source of truth; do not ask for a separate `custom.pack`.
