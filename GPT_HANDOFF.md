# GPT Handoff — Voices of the Void / Event Horizon Expansion

## Project identity
- Repository: https://github.com/skyehenryprower-ai/voices-of-the-void-event-horizon-mod
- Target: **Event Horizon: Space RPG 1.13.2**
- User plays on Android and performs in-game testing. Never claim a runtime test passed unless the user reports it.
- Original source archive supplied by user: `retromod`.

## Authoritative current build status
Latest compiled artifact: `Voices_of_the_Void_TCL_Expansion_1.13.2_FLEETS.ehmod`. It was rebuilt from the supplied legacy archive. It was attached in the prior ChatGPT conversation, but is **not** stored as a GitHub Release asset or repository binary. Do not claim a GitHub download exists for it.

- Original GUID and all 226 original image assets retained.
- Original archive: 1,493 JSON records; rebuilt database: 1,685 JSON records.
- Structural archive decode/decompress/re-encode round-trip and JSON parsing passed.
- SHA-256: `9cb6fc8ada2c8ac37e309b2ef7d12256abd65581f36d175424b9db954f23faee`.
- **Not tested in-game.** Structural validation does not prove that the game accepts or displays all content.

This compiled-build status is authoritative over stale statements in older design notes that say only a faction-only patch exists. Update older docs if doing further repository maintenance.

## Content in the latest compiled build
- 12 faction definitions: T.C.L., Venus Empire, Mars People, Kitsune Clans, Dragon Clans, Reptilian Houses, Gray Collective, Saiyan Empire, Freeza Empire, Gigas / Universe 2, Felegios, and Insectoids.
- 24 ship records and 24 saved ship builds, using existing embedded in-game hull artwork/models; faction engine colours are tinted.
- 12 faction-specific weapons with linked weapon/ammunition records.
- 12 faction armour modules and 12 component-stat records.
- 48 technology unlock records (two ships, one weapon, one armour unlock per faction).
- 12 enemy fleet groups and 12 combat encounter records.
- T.C.L. Black Fly added as a selectable starting ship without removing existing starter options. Build ID: `82100000`.

## Technical record types
- Ships: ItemType 6.
- Saved ship builds: ItemType 8.
- Equipment: ItemType 1.
- Component stats: ItemType 11.
- Technology unlocks: ItemType 10.
- Encounter events: ItemType 15.
- Enemy fleet compositions: ItemType 18.
- Faction records: ItemType 14.
- Starting setup: ItemType 101.

## Design requirements to preserve
- T.C.L. is a defensive, industrial rebel faction; dark navy blue/orange palette; home star lore name **Urth**; reclaimed Bydo-inspired stronghold outside the home system, called **Bydo Citadel**.
- T.C.L. should be close allies with Mars People and Kitsune Clans, friendly/peaceful with Dragon Clans, and defensive rather than needlessly aggressive.
- Mars People are squid/octopus-inspired and generally peaceful. Kitsune Clans are fox-inspired. Dragon Clans are peaceful unless threatened.
- Venus Empire is an aggressive, biologically themed colonial power.
- Saiyan Empire should feel rugged and early-industrial rather than technologically perfect.
- Freeza Empire is hierarchical and pragmatic; respectful relations can be possible.
- Felegios and Insectoids are requested additional species/factions. Proposed faction names: **Felegian Star League** and **Chitin Accord**. These are original expansion concepts, not verified game canon.
- Existing ship named **Hunter** must not be confused with the separate orange Bydo Hunter shop-item concept.
- User requested concepts including Space Pyramid, Jaws Dune Eater, Meteor Pod and Bydo Hunter. The current compiled build uses existing hull artwork; these custom visual concepts are not newly drawn or modeled.

## Remaining work
1. Obtain exact Android in-game results from the user: does the mod load; do all 12 factions appear; do technology trees and ship images render; does Black Fly appear among starting ships; do encounters spawn?
2. Fix runtime errors only after receiving the exact symptom, screenshot, or log. Do not invent compatibility fixes without evidence.
3. Investigate whether the game has a supported mechanism for faction diplomacy, named home-star placement, campaign faction selection, and shop/economy entries. The basic faction record schema inspected so far does not itself establish these features; do not claim planned lore relationships are implemented unless matching supported records are found and validated.
4. If custom ship sprites or meshes are later made, integrate them only after confirming the game's accepted asset format, naming, and references. Current ship records reuse existing embedded game assets.
5. If the binary is later uploaded, add it as a clearly identified release asset and verify the resulting URL. Until then, describe it as attached to the earlier ChatGPT conversation, not downloadable from GitHub.

## User workflow constraints
- User wants finished mod work, not a programming tutorial.
- User tests on Android; leave emulator testing to the user.
- Never say “verified in-game” or “fully playable” based only on JSON/archive checks.
- Do not claim files were uploaded to GitHub unless a successful GitHub write or Release upload is confirmed.
- Preserve the user's original archive/GUID and existing content when rebuilding.
