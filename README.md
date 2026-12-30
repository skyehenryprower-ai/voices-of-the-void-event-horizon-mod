# Event Horizon: Space RPG — T.C.L. & Species Expansion

Target: **Event Horizon: Space RPG 1.13.2**

This repository contains the design and source data for a T.C.L. and outer-civilizations expansion.

## Current deliverable

A **faction-only JSON patch** is available in [FactionExpansion](FactionExpansion/). It adds 12 faction definitions using the fields confirmed by the supplied archive: `ItemType`, `Id`, `Name`, and `Color`.

- Original archive inspected: 1,493 JSON records, 226 image assets, 10 existing factions.
- Patch created: 12 new faction JSON records, IDs 720001–720012.
- Total faction definitions represented after merging: 22.
- Optional distance fields were omitted rather than guessed.
- [Download the GitHub source archive](https://github.com/skyehenryprower-ai/voices-of-the-void-event-horizon-mod/archive/refs/heads/main.zip) to get the faction JSON files and project documentation. This is source data, not a compiled .mod.

## Important limits

This is **not a complete compiled .mod package**. The original archive is not included in the faction patch. The patch does not add ship records or loadouts, custom art, faction rosters, named star placements, diplomacy links, campaign-start selection, or economy/shop integration. These remain design goals and require additional supported data linking.

## Testing

The 12 standalone JSON files were parsed and checked for unique faction IDs within ItemType 14. **No in-game test has been performed.** The player must test the merged result in Event Horizon 1.13.2.

## Design

See [DESIGN.md](DESIGN.md) for faction lore, relationships, and planned visual direction. See [BUILD_REPORT.md](BUILD_REPORT.md) for the exact scope and validation status.
