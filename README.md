# Event Horizon: Space RPG — T.C.L. & Species Expansion

Target: **Event Horizon: Space RPG 1.13.2**

## Compiled mod

A rebuilt **legacy-format `.ehmod` archive** was produced from the supplied `retromod` base. It preserves the original content and appends 12 faction records. The binary was attached in the original ChatGPT conversation; it has not been uploaded as a GitHub release asset.

## Included faction expansion

The original 10 factions are retained. The mod adds:
- T.C.L.
- Venus Empire
- Mars People
- Kitsune Clans
- Dragon Clans
- Reptilian Houses
- Gray Collective
- Saiyan Empire
- Freeza Empire
- Gigas / Universe 2
- Felegios
- Insectoids

The added records use `ItemType`, `Id`, `Name`, and `Color`.

## Structural validation of faction build

- Original database: 1,493 JSON records and 226 image assets.
- Rebuilt database: 1,505 JSON records and 226 image assets.
- Factions: 10 original + 12 added = 22.
- The archive was independently decoded, decompressed, and parsed using the legacy archive algorithm.
- SHA-256: `a36642bc8a93019b8c52c8c8c824d6f41bdbfeed67eead6d4cafc61245316239`.

**No in-game test has been performed.** The existing compiled build is a faction expansion only.

## Ship and technology design

[`SHIP_TECH_BLUEPRINT.md`](SHIP_TECH_BLUEPRINT.md) now defines:
- Three planned hull roles for each of the 12 factions.
- The T.C.L. **Black Fly** as a planned starter scout.
- Faction-specific technology progressions for defensive and utility systems (engines, shields, sensors, repair, power, navigation, cargo, and structural upgrades).
- A record-mapping and validation checklist for ship hulls, builds, equipment, tech unlocks, encounters, and starting setup.

These are design specifications, **not yet game records**. No unverified database schema, component IDs, ship IDs, or asset names have been fabricated. The source archive and extracted database were not available in the current continuation workspace, so database-dependent records could not safely be built.

## Outstanding implementation

- Add verified ship hull records and faction ship builds.
- Add verified defensive/utility equipment and technology unlock records.
- Connect encounter fleets to valid ship builds.
- Integrate custom art and verify all asset references.
- Decide whether the Black Fly is an additional selectable starter or replaces an existing starter before editing global starting setup.
- Add star placements, diplomacy, campaign-start integration, and economy/shop integration where supported by the actual game schema.

See [BUILD_REPORT.md](BUILD_REPORT.md), [DESIGN.md](DESIGN.md), [SHIP_TECH_BLUEPRINT.md](SHIP_TECH_BLUEPRINT.md), and [GPT_HANDOFF.md](GPT_HANDOFF.md).
