# Activation Failure Investigation — Event Horizon 1.13.2

Status: investigation documented; no replacement package produced.

## User-observed symptom

The mod is listed/recognised and begins loading, but the game returns to the default game configuration instead of starting with the mod active. This is a startup fallback, not a simple discovery/registration failure.

## What the repository currently contains

- Twelve standalone ItemType 14 faction JSON definitions under `FactionExpansion/`.
- Design and audit documentation.
- No original `retromod` source archive.
- No decoded 1,719-record source tree or asset bundle.
- No compiled `.ehmod` artifact or GitHub Release.

The faction JSON files are source fragments only. They are not a complete mod package and cannot replace the original archive.

## Verified source facts from the earlier source audit

- Original mod name: `RetroMod`
- Original GUID: `e52750e3-654b-4c15-9d45-39006ffe8e52`
- Original source size: 21,084,965 bytes
- Original source SHA-256: `d53ef75f90685afb334fc755aee9a60170a832bd687e5fe5e9613266c669ad15`
- Decoded records: 1,719 total, including 1,493 JSON records and 226 images.
- The legacy XOR-obfuscated zlib container was identified.
- An unchanged-payload repack/decode round-trip was reported successful.

These facts establish that the source format can be decoded and round-tripped. They do not establish that a modified package is accepted by Event Horizon.

## Likely failure classes — not yet isolated

1. Container serialization or header metadata differs from the game's expected writer output.
2. One or more new records have invalid fields, references, or unsupported record types.
3. Record ordering, counts, lengths, or image references are inconsistent after repacking.
4. The mod's start/settings or campaign records fail during initialisation.
5. The game accepts the archive container but rejects data during startup and silently falls back to vanilla.

Do not claim any one of these is the confirmed cause without a game log or a controlled candidate build.

## Required recovery inputs

The actual original `retromod` binary (or the full decoded extraction ZIP) must be present in the working files. The current GitHub repository does not contain either artifact.

Then:
1. Reconstruct the original archive and verify its SHA-256 and original GUID.
2. Build a minimal candidate that preserves every original record and changes no gameplay data.
3. Confirm that this unchanged candidate is accepted before adding any faction records.
4. Add one validated faction record at a time, then the related ships/components/builds/technology using observed templates.
5. Repack and decode each candidate; compare all unchanged records and verify IDs, references, assets, counts, and lengths.
6. Produce a candidate `.ehmod` and let the user test activation on Android.
7. Only after user confirmation should the release be labelled as activating successfully.

## Current truth

No activation fix has been made or tested. The repository contains design/source fragments and audit notes, not a repaired installable mod. Do not publish a fabricated or unverified `.ehmod` link.
