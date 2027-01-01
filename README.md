# Event Horizon: Space RPG — T.C.L. & Species Expansion

Target: **Event Horizon: Space RPG 1.13.2**

## Repository status

This repository currently contains design documents and a 12-faction JSON source patch. A 21,088,394-byte `.ehmod` archive has been supplied in the current conversation, but it is not present in the GitHub repository and its internal format/contents have not been decoded or validated. The original editable `retromod` source and a compatible decoder/encoder remain unavailable. Therefore there is no verified GitHub mod download or release asset yet.

The repository tree contains documentation and the faction JSON patch only. The supplied archive is a separate conversation attachment; its presence does not prove that it can be safely edited or rebuilt. Treat this README as the authoritative repository status.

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

These files are source definitions, not a complete installable mod. They must be merged into a compatible Event Horizon database/archive only after the original source archive and format are available.

## Design scope

The design documents describe the requested fleets, ship concepts, weapons, armour, technology progression, encounters, diplomacy, economy, and faction lore. The former Gigas / Universe 2 geometric-fleet concept is now redesigned in the design catalogues as a unique Giygas-inspired red cosmic-ghost encounter. It is not specified as a conventional fleet or shop faction. The existing ID 720010 remains reserved until the original archive confirms the correct encounter/faction record relationship. These design goals must not be mistaken for implemented game content.

Current known boundary:
- No verified compiled package is present in this repository; the supplied `.ehmod` attachment has not been decoded or validated.
- No custom ship sprites or 3D meshes are present.
- No verified in-game implementation of diplomacy, home-star placement, campaign faction selection, or shop/economy changes is present.
- No Android runtime test has been performed.

## Required input to finish the actual mod

Restore or re-upload the original `retromod` archive (or the latest compiled `.ehmod` plus editable source). The archive is necessary to preserve the original GUID, existing records, images, and game-specific serialization. Once available, the build can be reconstructed and structurally validated. Android in-game testing remains the user's task.

See `GPT_HANDOFF.md`, `BUILD_REPORT.md`, `DESIGN.md`, and `SHIP_TECH_BLUEPRINT.md`.
