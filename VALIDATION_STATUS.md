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
