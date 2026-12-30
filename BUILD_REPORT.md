# Build Report — T.C.L. & Species Expansion

## Target and source

- Game: Event Horizon: Space RPG 1.13.2.
- Source: user-supplied retromod legacy archive.
- Original source payload: 1,493 JSON records, 226 image assets, 10 faction records.
- Original GUID preserved.

## Compiled expansion

- 12 faction records (IDs 720001–720012).
- 24 new ship hull records and 24 matching ship-build records.
- 12 faction-specific armour modules and 12 component-stat records.
- 48 technology unlock records.
- 12 faction-specific weapons, each with linked weapon and ammunition records.
- 12 enemy fleet groups (ItemType 18).
- 12 combat encounter records (ItemType 15).
- T.C.L. Black Fly starter build added to ItemType 101 StartingShipBuilds, preserving all existing starter choices.
- Final database: 1,685 JSON records and 226 original image assets.

## Ship roster

Each faction receives two playable/encounter-ready hull records based on existing in-game ships. Their model and icon references reuse image assets already embedded in the source archive. The T.C.L. Black Fly is based on the existing R9 hull artwork; the second T.C.L. ship is the Night Heron.

## Equipment and technology

Each faction receives one named weapon with linked ItemType 3 weapon and ItemType 4 ammunition records, plus one named armour module with a dedicated ItemType 11 component-stat record. Each faction's ItemType 10 progression unlocks its first ship, advanced ship, signature weapon, then signature armour. The new ship builds are based on existing saved game builds, with their ShipId, BuildFaction and IDs updated for the new faction.

## Combat encounters

Each new faction has an ItemType 18 enemy fleet group whose SpecificShips array points to the new saved build IDs. A matching ItemType 15 combat event references that fleet group. The event structure is cloned from an existing combat encounter template; its faction message, enemy reference, level and weight are updated. The encounter uses an existing valid loot table.

## Structural validation

- Archive re-serialized using the legacy zlib + XOR-stream envelope and trailing terminator.
- Independent decode/decompress round-trip passed.
- All JSON records parsed.
- All 226 original images retained.
- Every new ship's IconImage and ModelImage filename was found in the embedded image assets.
- New ItemType 18 fleet references were checked against ItemType 8 build IDs.
- Black Fly's starting build ID is 82100000 and is present in ItemType 101 StartingShipBuilds.
- SHA-256: d57fcfa5392fb9ba759963c12650bb10244de7c82efd8163180319150dce351b.

## Limitations and test status

- No new painted sprites or custom 3D ship meshes were produced; existing in-game hull models are reused as requested.
- No in-game test was performed. Android loading, tech-tree display, starter selection, ship rendering, and random encounter behavior still require user testing.
- A structurally valid record reference does not prove every runtime-specific game rule is satisfied.
- The binary is available as a ChatGPT attachment, not as a GitHub release asset.
