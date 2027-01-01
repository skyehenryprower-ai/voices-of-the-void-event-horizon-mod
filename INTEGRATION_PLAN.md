# Integration Plan — T.C.L. & Species Expansion

Target: Event Horizon: Space RPG 1.13.2

## Scope

The intended expansion contains these 12 factions: T.C.L., Venus Empire, Mars People, Kitsune Clans, Dragon Clans, Reptilian Houses, Gray Collective, Saiyan Empire, Freeza Empire, Giygas Rift Entity, Felegios and Insectoids.

The current `FactionExpansion/` JSON files are faction source fragments only. They are not a compiled mod and do not yet add fleets, equipment, technology, campaign selection, diplomacy or encounters.

## Confirmed source templates

The source archive audit records these observed ItemType templates:

- ItemType 14 — faction: `Id`, `Name`, `Color`, and optional distance fields.
- ItemType 6 — ship: faction ownership, ship category/size, image references, layout, barrels and built-in devices.
- ItemType 1 — component: faction, level, display category, component-stat reference, cell type and applicable weapon/ammunition references.
- ItemType 8 — ship build: ship reference, build faction, difficulty and component placements.
- ItemType 10 — technology: item reference, faction, price and dependency references.

Do not add fields or invent record shapes that are not supported by extracted templates.

## Integration order and gates

### Gate 0 — preserve the original
- Keep the original mod GUID and all original records/assets.
- Preserve a copy of the unmodified source archive.
- Establish a reproducible decode/repack/decode comparison before gameplay edits.

### Gate 1 — faction source
- Validate the 12 faction JSON fragments.
- Check all faction IDs against both the base mod and base-game database.
- Keep Giygas marked as an encounter-oriented placeholder; do not treat it as a normal fleet faction merely because it has an ItemType 14 definition.

### Gate 2 — faction-owned content
For each faction, add ship, component, weapon, ammunition and technology records only after confirming their templates and references from the source archive or base-game database. Use collision-free IDs and preserve image naming conventions.

### Gate 3 — ship builds
- Add builds only after their ship and component records exist.
- Validate every ship ID, component ID, barrel reference and placement against observed records.
- Do not remove references merely because they are absent from the mod archive; they may be base-game dependencies.

### Gate 4 — campaign and special behavior
Investigate the existing relations (ItemType 19), quest/mission (ItemType 15), encounter (ItemType 18), global settings (ItemType 100) and starting settings (ItemType 101) records.
- Implement alliances/diplomacy only through a confirmed supported mechanism.
- Implement campaign faction selection only through a confirmed supported mechanism.
- Implement the Giygas cosmic-horror encounter through confirmed encounter/quest/effect mechanisms, not guessed fields on a faction record.
- Treat Urth and the Bydo Citadel placement as unimplemented until a supported star/placement mechanism is found.

### Gate 5 — package validation
Before producing an installable candidate:
- Re-decode the rebuilt archive and compare all unchanged original records.
- Check record counts, record lengths, unique IDs, JSON validity and all cross-record references.
- Check all referenced images and preserve required assets.
- Confirm the rebuilt container's metadata and serialization against a known-good original.

### Gate 6 — user-side game test
- Produce and publish a candidate `.ehmod` only after the package checks pass.
- The user performs Android installation and startup testing.
- Do not describe activation as verified until the user confirms that the game starts with the mod active.

## Current blockers

1. The GitHub repository does not contain the original `retromod` binary or the decoded extraction archive needed for a controlled rebuild.
2. The faction JSON validator does not compile or validate an `.ehmod`.
3. Full ship/component/weapon/technology integration and reference validation have not been completed.
4. Diplomacy, named home-star placement and campaign faction selection are not established by the observed ItemType 14 template.
5. No modified package has been tested in Event Horizon; the reported startup fallback remains unresolved.

## Status language

Use “source validated” only for checks actually run against source files. Use “package validated” only after the rebuilt archive passes structural and reference checks. Use “game verified” only after a successful in-game test. These are separate milestones.
