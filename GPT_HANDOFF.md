# GPT Handoff — Event Horizon: Space RPG Mod

## Project
- Repository: https://github.com/skyehenryprower-ai/voices-of-the-void-event-horizon-mod
- Game: Event Horizon: Space RPG
- Target: 1.13.2
- User plays on Android and wants an installable `.ehmod` file. User performs in-game testing; never claim it passed unless user reports it.

## Source archive
- User-supplied file: `retromod`
- Legacy format: XOR stream + zlib payload.
- Decoded source: `retromod_unpacked.bin`
- Contains 1,493 JSON records, 226 images, and 10 ItemType 14 faction records.
- Preserve the original file.

## Current compiled artifact
- `Voices_of_the_Void_TCL_Expansion_1.13.2.ehmod`
- Rebuilt as a legacy Event Horizon archive, not a ZIP wrapper.
- Preserves all original records and 226 images.
- Adds 12 faction definitions, IDs 720001–720012.
- Result: 1,505 JSON records and 22 factions.
- Round-trip decode/decompress and JSON parsing passed.
- SHA-256: `a36642bc8a93019b8c52c8c8c824d6f41bdbfeed67eead6d4cafc61245316239`.
- Binary is attached in the ChatGPT conversation; no GitHub binary release asset is uploaded.
- In-game test has NOT been performed.

## Remaining work / boundaries
- This is a faction expansion, not the full planned T.C.L. content expansion.
- Named home-star placement, faction diplomacy, campaign-start selection, economy/shop links, custom art, and ship rosters are not implemented.
- Do not invent schema fields or values.
- User must perform the final in-game test and report any error exactly.
