# Event Horizon: Space RPG — T.C.L. & Species Expansion

Target: **Event Horizon: Space RPG 1.13.2**

## Compiled mod

A rebuilt **legacy-format `.ehmod` archive** is available as a ChatGPT attachment in this conversation:

`Voices_of_the_Void_TCL_Expansion_1.13.2.ehmod`

The archive was rebuilt from the supplied `retromod` base using the legacy Event Horizon XOR-stream + zlib format (not ZIP). It preserves the original content and appends 12 faction records.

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

The added records use `ItemType`, `Id`, `Name`, and `Color`. Optional distance values were omitted rather than guessed.

## Structural validation

- Original database: 1,493 JSON records and 226 image assets.
- Rebuilt database: 1,505 JSON records and 226 image assets.
- Factions: 10 original + 12 added = 22.
- Rebuilt archive was independently decoded, decompressed, and parsed using the legacy archive algorithm.
- SHA-256: `a36642bc8a93019b8c52c8c8c824d6f41bdbfeed67eead6d4cafc61245316239`.

**No in-game test has been performed.** This is a faction expansion only. Ship rosters, new ship records/art, diplomacy, named star placement, campaign-start selection, and economy/shop integration remain unfinished.

See [BUILD_REPORT.md](BUILD_REPORT.md), [DESIGN.md](DESIGN.md), and [GPT_HANDOFF.md](GPT_HANDOFF.md).
