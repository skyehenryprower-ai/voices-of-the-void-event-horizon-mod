# GPT Handoff — Voices of the Void / Event Horizon Expansion

## Project identity
- Repository: https://github.com/skyehenryprower-ai/voices-of-the-void-event-horizon-mod
- Target: **Event Horizon: Space RPG 1.13.2**
- User plays on Android and performs in-game testing. Never claim a runtime test passed unless the user reports it.
- The user has supplied the original-named file `retromod` in the current conversation. It is present at 21,084,965 bytes with SHA-256 `d53ef75f90685afb334fc755aee9a60170a832bd687e5fe5e9613266c669ad15`. Basic inspection identifies it only as opaque binary data: no recognized standard archive signature or readable record structure was found. This does not establish that it is encrypted or identify its exact format. **Do not ask the user to re-upload this same file.**
- The earlier `Voices_of_the_Void_TCL_Expansion_1.13.2_named.ehmod` attachment was also opaque in basic inspection. Neither file has been decoded.

## Verified repository state (2027-01-01)
The GitHub repository contains Markdown design/handoff/build documents and 12 small faction JSON files under `FactionExpansion/`. It does **not** contain:
- a decoded copy of the supplied `retromod` archive;
- a compatible decoder/encoder or format specification;
- a compiled `.ehmod` package;
- a verified rebuilt game database;
- custom ship art or meshes;
- a GitHub Release asset.

Earlier repository text claimed that a compiled package had been rebuilt and attached in a prior ChatGPT conversation. That artifact is not available in the current working context and cannot be verified or uploaded from the current repository state. Do not repeat that claim as a current downloadable build.

## Implemented source files
The folder `FactionExpansion/` contains 12 standalone ItemType 14 definitions with IDs 720001–720012. Their fields are `ItemType`, `Id`, `Name`, and `Color`. They are a faction-only JSON source patch, not a complete mod package.

Factions:
1. T.C.L.
2. Venus Empire
3. Mars People
4. Kitsune Clans
5. Dragon Clans
6. Reptilian Houses
7. Gray Collective
8. Saiyan Empire
9. Freeza Empire
10. Giygas Rift Entity (legacy ID 720010 reserved)
11. Felegios
12. Insectoids

## Design requirements to preserve
- T.C.L. is a defensive, industrial rebel faction; dark navy blue/orange palette; home star lore name **Urth**; reclaimed Bydo-inspired stronghold outside the home system, called **Bydo Citadel**.
- T.C.L. should be close allies with Mars People and Kitsune Clans, friendly/peaceful with Dragon Clans, and defensive rather than needlessly aggressive.
- Mars People are squid/octopus-inspired and generally peaceful. Kitsune Clans are fox-inspired. Dragon Clans are peaceful unless threatened.
- Venus Empire is an aggressive, biologically themed colonial power.
- Saiyan Empire should feel rugged and early-industrial rather than technologically perfect.
- Freeza Empire is hierarchical and pragmatic; respectful relations can be possible.
- Felegios and Insectoids are requested additional species/factions. Proposed faction names: **Felegian Star League** and **Chitin Accord**. These are original expansion concepts, not verified game canon.
- Existing ship named **Hunter** must not be confused with the separate orange Bydo Hunter shop-item concept.
- Requested ship concepts include Black Fly, Space Pyramid, Jaws Dune Eater, Meteor Pod and Bydo Hunter. These remain design targets until actual supported records/assets are added.
- The former Gigas / Universe 2 geometric fleet has been redesigned as a unique Giygas-inspired red cosmic-ghost space-monster encounter: Distant Echo, Red Apparition, Cosmic Distortion and Rift Heart. It should not receive a conventional seven-ship fleet or routine shop inventory. Keep legacy faction ID 720010 reserved until the real archive schema confirms whether it maps to an encounter, faction, or both. Encounter abilities/rewards remain concepts until supported ItemType/event fields are verified.

## Remaining work — blocked by missing codec/specification, not by missing upload
1. Identify the actual `retromod` binary format using a compatible Event Horizon 1.13.2 decoder/encoder, official format documentation, or an editable export from supported tooling. The user already supplied the binary; do not request it again.
2. Inspect the actual archive format, original GUID, record templates, embedded image assets, and existing IDs.
3. Integrate the 12 faction definitions without collisions.
4. Add and validate ship hull/build records, equipment and ammunition, armour/component stats, technology unlocks, encounter fleets/events, and any supported starting-faction/starting-ship configuration.
5. Investigate game-supported mechanisms for faction diplomacy, named home-star placement, campaign faction selection, and shop/economy entries. Do not claim lore relationships are implemented unless matching supported records are found.
6. Integrate ship images only using verified game asset formats and valid references. The requested custom visual concepts are not implemented merely by describing them.
7. Build the final `.ehmod`, run archive/JSON/reference validation, calculate a checksum, then upload the binary as a GitHub Release asset and verify its download URL.
8. User performs Android in-game testing. Never claim this has happened without the user's report.

## User workflow constraints
- User wants finished mod work, not a programming tutorial.
- User tests on Android; leave emulator testing to the user.
- Never say “verified in-game” or “fully playable” based only on structural checks.
- Never claim a file was uploaded to GitHub unless a successful upload/release operation is confirmed.
- Preserve the user's original archive/GUID and existing content when rebuilding.
