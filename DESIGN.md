# Expansion Design — T.C.L. and the Outer Civilizations

## Scope and implementation boundary

Target game: **Event Horizon: Space RPG 1.13.2**.

This document distinguishes implemented faction records from planned lore and content. The supplied `retromod` archive was decoded and rebuilt with 12 new ItemType 14 faction records. All original records and image assets were preserved. The rebuilt archive passed a local structural round-trip and JSON parsing check, but has not been tested in the game.

## T.C.L.

- **Identity:** independent rebel civilization with a practical, survival-oriented industrial culture.
- **Palette:** dark navy blue, orange, charcoal, and restrained warm-metal accents.
- **Home star:** Urth (lore intention; the confirmed faction record schema has no named-home-star field).
- **Capital stronghold:** Bydo Citadel, a reclaimed space ruin outside the home system (lore intention).
- **Culture:** resourceful, defensive, technically inventive, and protective of allied communities.
- **Economy theme:** industrial supplies, repair materials, modular ship parts, and legacy spacecraft (planned).
- **Diplomacy:** strongly cooperative with the Mars People and Kitsune Clans; peaceful with Dragon Clans (planned; no confirmed faction relationship field in the Faction record schema).
- **AI personality direction:** territorial defense and de-escalation (planned; not implemented by the faction record alone).

## Other civilizations

### Venus Empire
An expansionist, biologically themed colonial power. Its visual identity uses layered organic shapes, asymmetrical silhouettes, and vivid warning accents. Its role in the setting is a major source of political tension.

### Mars People
An aquatic-inspired civilization with squid- and octopus-like cultural motifs. Their society is curious, diplomatic, and community-oriented. They are close partners of T.C.L.

### Kitsune Clans
A network of independent, fox-inspired communities known for exploration, diplomacy, and elegant engineering. They maintain a close alliance with T.C.L.

### Dragon Clans
Ancient, proud civilizations whose architecture and spacecraft use broad, monumental forms. They prefer neutrality and peaceful relations unless threatened.

### Reptilian Houses
A collection of practical, tradition-minded societies. Their ships favor compact, layered, rugged construction and straightforward maintenance.

### Gray Collective
A distributed civilization with a quiet, research-oriented culture. Its spacecraft use smooth elliptical forms, sparse external machinery, and distributed sensor-like details.

### Saiyan Empire
A young and competitive civilization whose early technology is deliberately simple, rugged, and modular. The art direction should communicate a developing industrial base rather than advanced perfection.

### Freeza Empire
A highly organized, hierarchical civilization. Its visual identity uses smooth, standardized forms, pale surfaces, and restrained purple accents. Diplomacy is pragmatic: respect and reliable agreements can prevent conflict.

### Gigas / Universe 2
A rare, immense cosmic presence represented through geometric megastructures and unusual environmental phenomena. It should feel mysterious and exceptional rather than like an ordinary trade faction.

### Felegios — Felegian Star League
An original expansion concept for the Felegios species. The proposed identity is a cooperative league of independent settlements linked by trade routes and mutual-aid agreements. Suggested palette: deep teal, ivory, and copper. Proposed economy theme: navigation services, survey equipment, civilian modules, and maintenance. This is proposed lore, not verified original-game canon.

### Insectoids — Chitin Accord
An original expansion concept for the Insectoid species. The proposed identity is a network of specialist communities coordinated through a shared accord. Suggested palette: forest green, amber, and bronze, with segmented and hexagonal visual motifs. Proposed economy theme: habitat components, structural materials, and modular construction. This is proposed lore, not verified original-game canon.

## Relationship guide (planned, not implemented)

| Pairing | Intended relationship |
|---|---|
| T.C.L. ↔ Mars People | Close allies |
| T.C.L. ↔ Kitsune Clans | Close allies |
| T.C.L. ↔ Dragon Clans | Peaceful, friendly relations |
| T.C.L. ↔ unknown factions | Cautious, non-hostile by default |
| Venus Empire ↔ neighboring powers | Expansionist pressure and political tension |
| Freeza Empire ↔ respectful partners | Pragmatic cooperation is possible |
| Felegios ↔ other factions | Open to trade; no preset alliance assumed |
| Insectoids ↔ other factions | Cautious but trade-capable; no preset hostility |

The current Faction record schema does not provide faction-to-faction relationship fields. These intentions remain design notes until a supported diplomacy mechanism is confirmed.

## 2D spacecraft art direction (planned)

All ship concepts are top-down 2D sprites or modular layout illustrations. These art briefs are not yet wired into new game ship records.

- **T.C.L. industrial craft:** navy/orange panels, visible service sections, modular storage, and repair access.
- **Black Fly:** compact, angular T.C.L. silhouette with a recognizable central spine and paired propulsion pods.
- **Space Pyramid:** large arrowhead/pyramid silhouette with a strong central hull and separated external support modules.
- **Jaws Dune Eater:** huge segmented industrial silhouette with a broad jaw-like prow.
- **Meteor Pod:** small deployable support-craft silhouette, visually distinct from ordinary ships.
- **Bydo Hunter:** separate orange, alien-organic themed catalogue concept; distinct from the existing ship named Hunter.
- **Mars People:** rounded, flowing silhouettes with soft transitions.
- **Kitsune Clans:** elegant, swept silhouettes with balanced proportions.
- **Dragon Clans:** broad monumental hulls with scale-like surface patterning.
- **Reptilian Houses:** compact, layered, rugged silhouettes.
- **Gray Collective:** smooth saucer-like or elliptical silhouettes with distributed external details.
- **Saiyan Empire:** compact, spherical, modular craft with visibly replaceable sections.
- **Freeza Empire:** smooth, standardized, pale hulls with restrained purple accents.
- **Gigas:** enormous geometric structures that communicate scale and unfamiliarity.
- **Venus Empire:** asymmetric, organic, colonial silhouettes.
- **Felegian Star League:** streamlined teal-and-ivory craft with navigation markings and modular cargo sections.
- **Chitin Accord:** segmented green-and-amber hulls with hexagonal patterning and modular side sections.

## Implemented faction data

The rebuilt test package preserves the original 10 faction records and adds these 12 new records:

| ID | Faction | Colour |
|---:|---|---|
| 720001 | T.C.L. | `#123B66` |
| 720002 | Venus Empire | `#9E315A` |
| 720003 | Mars People | `#3F9EA8` |
| 720004 | Kitsune Clans | `#D98A35` |
| 720005 | Dragon Clans | `#8D4A2F` |
| 720006 | Reptilian Houses | `#647A3B` |
| 720007 | Gray Collective | `#8996A5` |
| 720008 | Saiyan Empire | `#D8A52B` |
| 720009 | Freeza Empire | `#8156B7` |
| 720010 | Gigas / Universe 2 | `#4A3C85` |
| 720011 | Felegios | `#2A8D8A` |
| 720012 | Insectoids | `#6C842C` |

The records use the confirmed fields `Name`, `Color`, `HomeStarDistance`, `HomeStarDistanceMax`, `WanderingShipsDistance`, and `WanderingShipsDistanceMax`. The official schema also defines additional flags, but none were guessed into these records.

## Technical workflow and status

1. Decoded the supplied original archive using its format's XOR stream and zlib payload.
2. Preserved the original metadata, all original structured records, and all 226 image assets.
3. Added 12 faction definitions using fields confirmed by the game's Faction schema.
4. Rebuilt the original archive format.
5. Re-opened the rebuilt archive, decompressed it, parsed every JSON record, and verified 22 total faction records.

**Not completed:** in-game test, named star placement, campaign-start faction selection, faction diplomacy, custom ship rosters, new ship art integration, and shop/economy integration. These require additional game schemas and record linking beyond the faction record itself.

