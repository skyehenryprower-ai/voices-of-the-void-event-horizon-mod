# Activation Fix — Controlled Recovery Gate

Target: Event Horizon: Space RPG 1.13.2  
Status: **blocked before binary rebuild**

## Symptom being fixed

The game recognises the mod and starts loading it, but then returns to the default game configuration. That means registration is succeeding; the failure is later in package loading or game initialisation.

## Evidence available in this repository

- The original archive format and decode/re-encode transform were previously identified.
- The original archive was previously audited as 21,084,965 bytes with SHA-256
  `d53ef75f90685afb334fc755aee9a60170a832bd687e5fe5e9613266c669ad15`.
- The source audit recorded 1,719 records, including 1,493 JSON records and 226 images.
- The repository currently contains the 12 faction JSON fragments and documentation, but not the original `retromod` binary or the extracted source archive.
- The faction validator checks only those fragments. It cannot diagnose the startup fallback.

## Why no speculative package change is being made

Without the exact source bytes and a known-good baseline candidate, changing headers, GUIDs, record counts, compression, record order, or startup records would be guesswork. A guessed change could make the archive invalid or destroy working RetroMod content. The original GUID and every original record and asset must be preserved.

## Required controlled fix sequence

1. Reintroduce the exact original `retromod` file (or the full `RetroMod_extracted_source_audit.zip`) into the working conversation.
2. Verify its byte size and SHA-256 against the audit above. If they differ, stop and identify the source version before editing.
3. Decode the archive and verify record count, payload length, original name and GUID.
4. Repack the unchanged payload, decode it again, and compare byte-for-byte. This is the baseline round-trip gate.
5. Produce a no-content-change package candidate using the recovered original metadata. Do not add faction content yet.
6. Compare the candidate container/header and record table against the original. Any changed metadata must be explained by the format, not guessed.
7. Only after the unchanged candidate passes structural checks, add one minimal faction record and validate again.
8. Add the remaining faction, ship, component, weapon, ammunition, build and technology records in small batches, validating every cross-reference and asset.
9. Publish a candidate only after the package is structurally valid. The user then tests it in Event Horizon on Android and reports whether it stays active.

## What can be claimed now

- Source-fragment validation has passed in GitHub Actions.
- The archive format and historical source inventory are documented.
- **No startup-fallback fix has been produced yet.**
- **No modified archive has been tested in-game.**
- No installable release should be linked until a real candidate exists.

## Required next input

Upload `retromod` again in this conversation, preferably the exact original 21,084,965-byte file. The file is not currently present in the conversation file list or the repository, so the binary rebuild cannot safely proceed yet.
