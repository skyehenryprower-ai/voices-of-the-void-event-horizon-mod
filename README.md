# Event Horizon: Space RPG — T.C.L. & Species Expansion

> The GitHub repository name is **Voices of the Void Event Horizon Mod**. The project targets **Event Horizon: Space RPG, version 1.13.2**.

This repository contains the source notes and faction-data work for an original expansion centered on T.C.L. and additional civilizations.

## Project status

**Faction-data test build created; not yet verified in-game.**

The supplied `retromod` archive was decoded, its original records and 226 image assets were preserved, and 12 new faction definitions were appended using the game's documented Faction fields. The rebuilt package passed a local archive round-trip and JSON parsing check. This is a structural validation only, not an in-game test.

## Included faction definitions

The original 10 factions are preserved. The build adds:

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

Each added entry uses the confirmed faction data fields: name, colour, home-star distance range, and wandering-ship distance range.

## Important implementation limits

The current game faction schema does not expose a named home-star field, faction-to-faction diplomacy, or custom campaign-start faction selection. Those requested features are therefore documented as design goals, not falsely marked as implemented. The new factions also do not yet have dedicated ship rosters, map placements, or custom art wired into game records.

No in-game testing has been performed; that remains for the player.

## Files

- [Faction and world design](DESIGN.md)
- [Build and validation report](BUILD_REPORT.md)

## Download status

The rebuilt `.mod` test package has been generated in the current ChatGPT session, but a GitHub binary release asset has not been published. The repository's automatic ZIP download contains the documentation and build notes, not the mod binary.

