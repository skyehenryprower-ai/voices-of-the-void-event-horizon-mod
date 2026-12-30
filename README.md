# Event Horizon: Space RPG — T.C.L. & Species Expansion

Target: **Event Horizon: Space RPG 1.13.2**

## Latest compiled build

The latest local artifact is **Voices_of_the_Void_TCL_Expansion_1.13.2_FLEETS.ehmod**. It was rebuilt from the user-supplied retromod legacy archive. The original GUID and original content/assets are preserved.

The binary is attached in the ChatGPT conversation, not uploaded as a GitHub release asset.

## Added content

- 12 faction definitions (T.C.L., Venus Empire, Mars People, Kitsune Clans, Dragon Clans, Reptilian Houses, Gray Collective, Saiyan Empire, Freeza Empire, Gigas / Universe 2, Felegios, Insectoids).
- 24 faction ship records and 24 matching saved ship builds. These reuse existing in-game hull artwork/models as requested; engine colours are faction-tinted.
- 12 faction-specific armour modules with individual component-stat records.
- 36 technology unlock records (two ship unlocks and one signature armour unlock per faction).
- 12 encounter fleet groups and 12 combat encounter records. Each fleet references the newly created saved ship builds.
- T.C.L. **Black Fly** added as an additional selectable starting ship without removing the existing starter choices.

## Validation

- 1,637 JSON records parsed after rebuilding.
- All 226 original embedded image assets retained.
- All new ship model/icon image references checked against embedded assets.
- New encounter fleet entries checked against valid ship-build IDs.
- Black Fly starting-build reference checked.
- Legacy archive decoded and decompressed after rebuilding; JSON and record parsing passed.
- SHA-256: 423c68a1cfc950c4b9db70ac95aaeb9cbf66710d070f14021edd6ae911195a32.

**Not in-game tested.** The user must test the build in Event Horizon 1.13.2 on Android. Structural validation does not guarantee the game accepts every new record.

## Art limitations

The new ships use existing game models and image assets rather than newly drawn sprites or new 3D models. The faction armour items and technology/encounter records are newly authored. Further custom art can replace the reused hull visuals later.

See BUILD_REPORT.md, DESIGN.md, SHIP_TECH_BLUEPRINT.md, and GPT_HANDOFF.md.
