# Event Horizon: Space RPG — T.C.L. & Species Expansion

Target: **Event Horizon: Space RPG 1.13.2**

## Repository status

The repository contains design documents and a 12-faction JSON source patch. The user has now supplied the original-named `retromod` file in the current conversation (21,084,965 bytes; SHA-256 `d53ef75f90685afb334fc755aee9a60170a832bd687e5fe5e9613266c669ad15`). The file is present and preserved, but basic inspection identifies it only as opaque binary data: no recognized standard archive signature or readable record structure was found. Its exact format, encryption status, and internal contents are **not established**.

Therefore the source file is no longer missing. The remaining technical blocker is a compatible Event Horizon 1.13.2 decoder/encoder, format specification, or a known-good editable export that can identify and safely modify the archive. Do not guess a codec, alter the binary in place, or fabricate a rebuilt database.

There is no verified compiled GitHub mod download or release asset yet.

## Faction source patch

The `FactionExpansion/` directory contains 12 standalone ItemType 14 faction records:

- T.C.L.
- Venus Empire
- Mars People
- Kitsune Clans
- Dragon Clans
- Reptilian Houses
- Gray Collective
- Saiyan Empire
- Freeza Empire
- Giygas Rift Entity (legacy faction ID 720010 reserved pending archive/schema review)
- Felegios
- Insectoids

These files are source definitions, not a complete installable mod. They must be merged into a compatible Event Horizon database/archive only after its real serialization and record templates are available.

## Design scope

The design documents describe the requested fleets, ship concepts, weapons, armour, technology progression, encounters, diplomacy, economy, and faction lore. The former Gigas / Universe 2 geometric-fleet concept is redesigned as a unique Giygas-inspired red cosmic-ghost encounter, not a conventional fleet or shop faction. The existing ID 720010 remains reserved until the archive schema confirms the correct record relationship. Design goals must not be mistaken for implemented game content.

## Current known boundary

- The supplied `retromod` binary is present, but its format and contents are not decoded or validated.
- No compatible decoder/encoder or format specification is currently available.
- No verified compiled `.ehmod` package is present in this repository.
- No custom ship sprites or 3D meshes are present.
- No verified in-game implementation of diplomacy, home-star placement, campaign faction selection, or shop/economy changes is present.
- No Android runtime test has been performed.

## Required input to finish the actual mod

The original-named `retromod` file has already been supplied. The next required technical input is a compatible Event Horizon 1.13.2 archive decoder/encoder, official format documentation, or a plain editable database/export produced by the game's supported tooling. A known-good unmodified archive with the same format may also help identify the container, but must not be substituted for the user's source. Once the serialization is known, the archive can be inspected, merged, rebuilt, and structurally validated. Android in-game testing remains the user's task.

See `GPT_HANDOFF.md`, `BUILD_REPORT.md`, `DESIGN.md`, and `SHIP_TECH_BLUEPRINT.md`.
