# Validation Status

## Faction source validation

- Workflow: Validate faction source
- Run: [GitHub Actions run #1](https://github.com/skyehenryprower-ai/voices-of-the-void-event-horizon-mod/actions/runs/53103631872)
- Run ID: 53103631872
- Trigger commit: `762d516eb636189df4803beffdb00cc18173e147`
- Result: **success**
- Job: `validate` — completed successfully
- Main validation step: `Validate faction JSON source fragments` — completed successfully

The validator checks JSON parsing, object shape, required faction fields, ItemType 14, non-empty names/colors, unique IDs and the expected ID set 720001–720012.

## What this result means

The 12 standalone faction JSON source fragments passed the repository's automated source checks.

## What this result does not mean

This workflow does not decode or rebuild the original archive, validate the full game's record references, compile an `.ehmod`, or launch Event Horizon. It is not an installation or activation test.

## Remaining package gates

- Recover the original `retromod` binary or full decoded extraction into the build workspace.
- Reconstruct and preserve the original records/assets and GUID.
- Integrate faction-owned ships, components, weapons, ammunition, builds and technology using verified templates.
- Validate cross-record references, IDs, image references and container serialization.
- Build and publish a candidate `.ehmod`.
- Have the user test activation on Android before calling it game-verified.


## Latest uploaded full-package audit

The uploaded `Voices_of_the_Void_TCL_Expansion_1.13.2_all_factions_boosted.ehmod` was decoded and inspected on 2027-01-01.

- Container decoding: passed.
- JSON parsing: 1,630 of 1,630 records passed.
- Embedded assets: 226 records found.
- Faction inventory: 22 total, including all 12 expansion IDs.
- Duplicate IDs: none found within the inspected ItemType groups.
- Ship-build to ship references: 210 of 210 point to a ship record in this package.

See [LATEST_UPLOAD_AUDIT.md](LATEST_UPLOAD_AUDIT.md) for the exact file hash, metadata, inventory and limitations.

This is a manual structural audit, not a game-runtime test. The reported Android fallback remains unresolved; successful decoding and JSON parsing do not establish that the game's database loader accepts every record or initialization setting.
