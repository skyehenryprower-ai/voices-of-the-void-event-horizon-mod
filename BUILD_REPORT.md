# Build Report — Faction Data Test Build

## Target

Event Horizon: Space RPG 1.13.2. Source archive: user-supplied `retromod`.

## Changes made

- Preserved the original mod metadata and all original records.
- Preserved all 226 original image assets.
- Preserved the original 10 faction records.
- Added 12 new ItemType 14 faction records:
  T.C.L., Venus Empire, Mars People, Kitsune Clans, Dragon Clans, Reptilian Houses, Gray Collective, Saiyan Empire, Freeza Empire, Gigas / Universe 2, Felegios, and Insectoids.
- Used the documented Faction fields for name, colour, and home-star / wandering-ship distance ranges.

## Structural validation

- Rebuilt archive decompressed successfully.
- All JSON records parsed successfully.
- 1,505 JSON records present after rebuild.
- 226 binary image assets preserved.
- 22 faction records present (10 original + 12 added).
- No in-game test was performed.

## Known limitations

The current Faction schema does not contain a named home-star field, faction relationship fields, or a player campaign-start selection field. The package therefore adds faction definitions only. Dedicated ship rosters, map placement, diplomacy, economy integration, and custom art remain unfinished.

## Artifact status

The rebuilt `.mod` package was generated locally in the ChatGPT session. A GitHub binary release asset has not been uploaded; the GitHub repository currently hosts the design and build documentation.
