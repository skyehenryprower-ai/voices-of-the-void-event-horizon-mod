# Activation Fix — Controlled Recovery Gate

Target: Event Horizon: Space RPG 1.13.2

## Latest recovery update — 2027-01-01

The user re-uploaded the original `retromod` archive. The uploaded file was read successfully and its identity check matches the historical source audit:

- Size: **21,084,965 bytes** (matches)
- SHA-256: `d53ef75f90685afb334fc755aee9a60170a832bd687e5fe5e9613266c669ad15` (matches)

This confirms that the re-upload is the same original archive recorded in the audit. It does not yet mean that a rebuilt or repaired package exists.

## Symptom being fixed

The game recognises the mod and starts loading it, but then returns to the default game configuration. Registration is succeeding; the failure occurs later in package loading or game initialisation.

## Why no speculative package change is being made

The original archive has now been recovered and identity-checked. The remaining controlled work is to decode it, inspect the exact records and container metadata, create an unchanged baseline candidate, and then isolate the startup fallback. Changing headers, GUIDs, record counts, compression, record order, or startup records without that evidence would be guesswork and could damage the working RetroMod content.

## Controlled fix sequence

1. **Original archive identity — PASS.** Exact size and SHA-256 match the audit.
2. Decode the archive and verify record count, payload length, original name and GUID.
3. Repack the unchanged payload, decode it again, and compare byte-for-byte. This is the baseline round-trip gate.
4. Produce a no-content-change package candidate using the recovered original metadata.
5. Compare the candidate container/header and record table against the original. Any changed metadata must be explained by the format, not guessed.
6. Only after the unchanged candidate passes structural checks, add one minimal faction record and validate again.
7. Add the remaining faction, ship, component, weapon, ammunition, build and technology records in small batches, validating every cross-reference and asset.
8. Publish a candidate only after the package is structurally valid. The user then tests it in Event Horizon on Android and reports whether it stays active.

## Current state

- Original source archive re-uploaded and identity-checked: **PASS**.
- Full decode and record-level reinspection of this upload: **PENDING**.
- Unchanged rebuilt candidate: **NOT YET PRODUCED**.
- Startup-fallback cause isolated: **NO**.
- Activation fix produced: **NO**.
- Modified archive tested in-game: **NO**.

The previous audit records 1,719 records (1,493 JSON records and 226 images), original mod name `RetroMod`, and original GUID `e52750e3-654b-4c15-9d45-39006ffe8e52`. These are prior audit findings; the new upload's identity check confirms it is the same source file.

## Next operation

Complete the binary decode and unchanged-payload baseline rebuild using the now-verified original archive. Do not publish an installable `.ehmod` until that process produces a real candidate and its structure has been checked.
