# GPT Handoff — Event Horizon: Space RPG Mod

## Project

- Repository: https://github.com/skyehenryprower-ai/voices-of-the-void-event-horizon-mod
- Game: Event Horizon: Space RPG 1.13.2.
- User plays on Android and performs in-game testing. Never claim an in-game test passed unless the user reports it.

## Latest build artifact

Voices_of_the_Void_TCL_Expansion_1.13.2_FLEETS.ehmod is compiled in the current conversation workspace and attached to the user. It is not uploaded as a GitHub release asset.

- Original uploaded source: retromod.
- Legacy archive format: zlib payload encrypted with the XOR stream; trailing zero terminator.
- Original GUID preserved.
- Original 1,493 JSON records and 226 image assets retained.
- Final: 1,685 JSON records, 226 images.
- SHA-256: 9cb6fc8ada2c8ac37e309b2ef7d12256abd65581f36d175424b9db954f23faee.
- Structural round-trip and JSON parsing passed. Not in-game tested.

## Added content

- 12 factions: IDs 720001–720012.
- 24 new ship records and 24 saved ship builds. Models and icon assets reuse embedded in-game ship artwork; engine colours are faction-tinted.
- 12 faction-specific weapons (each with linked weapon and ammunition records), 12 faction armour modules and 12 dedicated component-stat records.
- 48 technology unlock records: two ship unlocks, one signature weapon and one signature armour unlock per faction.
- 12 enemy fleet groups and 12 combat encounter records.
- T.C.L. Black Fly is added as an additional selectable starting ship. Its build ID is 82100000; existing starter options are preserved.

## Technical structure

- Ships: ItemType 6.
- Saved ship builds: ItemType 8.
- Equipment: ItemType 1.
- Component stats: ItemType 11.
- Technology unlocks: ItemType 10.
- Encounter events: ItemType 15.
- Enemy fleet compositions: ItemType 18.
- Starting setup: ItemType 101.

The new encounter fleet SpecificShips entries point to the newly created ItemType 8 build IDs. New ships reference image filenames found in the embedded source image assets. Faction armour uses a dedicated ItemType 11 stats record per faction.

## Remaining work / limitations

- No newly painted ship sprites or custom 3D meshes yet; the current ship visuals reuse in-game models, per user request.
- No in-game testing yet. User must verify mod loading, ship images, tech trees, Black Fly starter selection, and encounters on Android.
- If any encounter still skips, request the exact in-game symptom and refine the event/fleet schema against the user's result.
- Do not claim the binary is on GitHub; GitHub repo docs are updated, but the binary remains attached in ChatGPT.
