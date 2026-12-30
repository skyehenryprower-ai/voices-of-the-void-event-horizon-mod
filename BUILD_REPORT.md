# Build Report — T.C.L. Faction Expansion

## Target
Event Horizon: Space RPG 1.13.2. Source archive: user-supplied `retromod`.

## Source inspection
- Decoded the original legacy archive using its XOR-stream and zlib format.
- Found 1,493 JSON records, 226 image assets, and 10 original ItemType 14 faction records.
- Original archive was preserved unchanged.

## Compiled mod
- Added 12 ItemType 14 faction records, IDs 720001–720012.
- Preserved all 1,493 original JSON records and all 226 original images.
- Rebuilt total: 1,505 JSON records, 226 images, and 22 faction records.
- Output: `Voices_of_the_Void_TCL_Expansion_1.13.2.ehmod`.
- Output uses the legacy Event Horizon archive format: serialized database, zlib compression, XOR stream, and trailing terminator. It is not a ZIP file.
- SHA-256: `a36642bc8a93019b8c52c8c8c824d6f41bdbfeed67eead6d4cafc61245316239`.

## Structural validation
- Independently decoded and decompressed the generated archive using the documented legacy extractor algorithm.
- Confirmed exact round-trip payload match.
- Parsed all 1,505 JSON records.
- Confirmed 22 faction records and no duplicate faction IDs.
- Confirmed all 226 original images remain present.

## Not completed
- In-game loading test.
- Ship records or loadouts, custom ship art, faction-specific rosters, named star placement, diplomacy, campaign-start selection, and economy/shop integration.

## Artifact status
The compiled `.ehmod` is attached in the ChatGPT conversation. No binary release asset has been uploaded to GitHub. In-game testing remains outstanding.
