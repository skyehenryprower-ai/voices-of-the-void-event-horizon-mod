# Build Report — Faction-Only Source Patch

## Target
Event Horizon: Space RPG 1.13.2. Source archive: user-supplied `retromod`.

## Source inspection
- Decoded and parsed the supplied legacy archive.
- Found 1,493 JSON records and 226 image assets.
- Found 10 existing ItemType 14 faction records.
- The uploaded archive itself was not modified or overwritten.

## Patch created
- Added 12 standalone ItemType 14 faction JSON records:
  T.C.L., Venus Empire, Mars People, Kitsune Clans, Dragon Clans, Reptilian Houses, Gray Collective, Saiyan Empire, Freeza Empire, Gigas / Universe 2, Felegios, and Insectoids.
- IDs: 720001–720012.
- Fields used: `ItemType`, `Id`, `Name`, and `Color`.
- Optional distance values were left unset because no project-approved values were supplied and they should not be guessed.
- The patch ZIP contains only the 12 new faction records, a manifest, and installation notes. It does not contain the original database or any ship/loadout content.

## Structural validation
- All 12 JSON files parse successfully.
- All 12 IDs are unique within ItemType 14 and do not collide with the 10 original faction IDs.
- Source archive inspection counts: 1,493 JSON records, 226 images, 10 factions.
- Merged faction total would be 22.

## Not completed
- Compiled full .mod package.
- In-game loading test.
- Ship records or loadouts, custom ship art, faction-specific rosters, named star placement, diplomacy, campaign-start selection, and economy/shop integration.

## Artifact status
- Faction-only patch ZIP is available in the repository and as a ChatGPT file attachment.
- No complete playable release is published.
- In-game testing remains for the player.
