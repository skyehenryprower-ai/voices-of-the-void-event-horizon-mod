# Expansion Design — T.C.L. and the Outer Civilizations

## Scope and implementation boundary

Target game: **Event Horizon: Space RPG 1.13.2**.

This document is a design specification, not a claim that these systems are already implemented. The uploaded `retromod` archive is now available for inspection; native records and assets must still be decoded and checked before any playable package can be claimed. Do not invent schema fields or overwrite existing records based on assumptions.

The current design work focuses on faction identity, peaceful diplomacy, setting, economy themes, and non-functional 2D ship art direction. Species whose canonical in-game lore has not yet been confirmed are listed without invented backstory.

## T.C.L.

- **Identity:** independent rebel civilization with a practical, survival-oriented industrial culture.
- **Palette:** dark navy blue, orange, charcoal, and restrained warm-metal accents.
- **Home star:** Urth.
- **Capital stronghold:** Bydo Citadel, a reclaimed space ruin outside the home system.
- **Culture:** resourceful, defensive, technically inventive, and protective of allied communities.
- **Economy theme:** abundant industrial supplies, repair materials, modular ship parts, and legacy spacecraft.
- **Diplomacy:** strongly cooperative with the Mars People and Kitsune Clans; peaceful with Dragon Clans; cautious toward unfamiliar powers.
- **AI personality direction:** prioritize territorial defense and de-escalation; do not make the faction initiate hostility toward peaceful neighbors.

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

### Feleigios
**Newly added to the expansion roster at the user's request.** The species name is recorded as supplied. Its canonical appearance, culture, faction relationships, and ship style must be taken from the game's original data or confirmed references before creating detailed lore or assets; no traits are being guessed here.

### Insectoids
**Newly added to the expansion roster at the user's request.** Preserve the game's established Insectoid species identity when adapting it. The art brief can use clearly insect-like silhouettes and segmented visual motifs, but specific biology, culture, diplomacy, and faction behavior must be confirmed from the source material before implementation.

## Relationship guide

| Pairing | Intended relationship |
|---|---|
| T.C.L. ↔ Mars People | Close allies |
| T.C.L. ↔ Kitsune Clans | Close allies |
| T.C.L. ↔ Dragon Clans | Peaceful, friendly relations |
| T.C.L. ↔ unknown factions | Cautious, non-hostile by default |
| Venus Empire ↔ neighboring powers | Expansionist pressure and political tension |
| Freeza Empire ↔ respectful partners | Pragmatic cooperation is possible |
| Feleigios / Insectoids ↔ other factions | Preserve source-game relationships until verified |

These are narrative intentions. They must be mapped to real game diplomacy fields only after the source format is confirmed.

## 2D spacecraft art direction

All ship concepts are **top-down 2D sprites** or modular layout illustrations, not 3D models. Silhouettes should remain readable at the game's normal display scale.

- **T.C.L. industrial craft:** navy/orange panels, visible service sections, modular storage, paired propulsion visual language, and repair access.
- **Black Fly:** compact, angular T.C.L. patrol/destroyer silhouette with a recognizable central spine and paired propulsion pods.
- **Space Pyramid:** large arrowhead/pyramid silhouette with a strong central hull and separated external support modules.
- **Jaws Dune Eater:** huge segmented industrial silhouette with a broad jaw-like prow; the design should read as a heavy boss-class vessel without relying on copied source artwork.
- **Meteor Pod:** small deployable support-craft silhouette, visually distinct from ordinary ships.
- **Bydo Hunter:** a separate orange, alien-organic themed catalogue concept; it must not reuse or replace the existing ship named Hunter.
- **Mars People:** rounded, flowing silhouettes with soft transitions.
- **Kitsune Clans:** elegant, swept silhouettes with balanced proportions.
- **Dragon Clans:** broad monumental hulls with scale-like surface patterning.
- **Reptilian Houses:** compact, layered, rugged silhouettes.
- **Gray Collective:** smooth saucer-like or elliptical silhouettes with distributed external details.
- **Saiyan Empire:** compact, spherical, modular craft with visibly replaceable sections.
- **Freeza Empire:** smooth, standardized, pale hulls with restrained purple accents.
- **Gigas:** enormous geometric structures that communicate scale and unfamiliarity.
- **Venus Empire:** asymmetric, organic, colonial silhouettes.
- **Feleigios:** defer to the original game's species artwork and ship silhouettes once identified in the archive.
- **Insectoids:** insect-inspired top-down silhouettes with segmented visual patterning; match the original game's established designs rather than inventing new biological details.

## Technical workflow

1. Inventory the uploaded archive and identify its real file structure.
2. Preserve all original records and assets.
3. Confirm the exact schema for factions, ships, layouts, shops, and diplomacy.
4. Add only records supported by that schema; avoid guessed fields.
5. Create original 2D art assets in the game's accepted formats and dimensions.
6. Validate file references, identifiers, and archive integrity.
7. Package a clearly labelled test build. No claim of in-game testing will be made unless a real game test is performed.

## Current status

The original `retromod` archive has been re-attached in this conversation. Its internal format has not yet been decoded or validated, so the repository currently contains design documentation rather than a playable mod build.
