# GPT Handoff — Event Horizon: Space RPG Mod

## Project
- Repository: https://github.com/skyehenryprower-ai/voices-of-the-void-event-horizon-mod
- Game: Event Horizon: Space RPG
- Target: 1.13.2
- User plays on Android and wants a direct GitHub download when a complete release is genuinely available.
- User performs in-game testing. Never claim in-game testing passed unless the user reports it.

## Verified source archive inspection
- User-supplied file: `retromod`
- Decoded with the legacy archive format and parsed successfully.
- Contains 1,493 JSON records, 226 image assets, and 10 ItemType 14 faction records.
- Preserve the original file; do not overwrite it.

## Current deliverable
- A faction-only source patch exists under `FactionExpansion/`.
- It adds 12 ItemType 14 records, IDs 720001–720012: T.C.L., Venus Empire, Mars People, Kitsune Clans, Dragon Clans, Reptilian Houses, Gray Collective, Saiyan Empire, Freeza Empire, Gigas / Universe 2, Felegios, and Insectoids.
- Only fields confirmed from the supplied Faction records are used: ItemType, Id, Name, Color.
- Optional distance values are intentionally omitted rather than guessed.
- Patch ZIP contains only those faction JSONs, manifest, and install notes. It is not a compiled full .mod and does not include the original archive.

## Remaining work / boundaries
- Do not claim a complete playable mod exists.
- Do not invent schema fields or values.
- Named home-star placement, faction diplomacy, campaign-start selection, economy/shop links, custom art, and ship rosters are not implemented.
- Do not modify combat equipment or loadouts.
- Any future full build must preserve the original data, validate all JSON and archive structure, and clearly separate structural validation from in-game testing.
- User must perform the final in-game test.
