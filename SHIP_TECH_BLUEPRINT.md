# Ship & Technology Blueprint — Event Horizon 1.13.2

This is the implementation blueprint for the 12-faction expansion. It deliberately separates **design-ready content** from **game-schema-verified records**. No unverified ItemType fields, ship IDs, component IDs, or image names are invented here.

## Shared implementation rules

- Reuse existing in-game hull models and image assets where a verified match exists.
- Give each faction a recognizable hull silhouette through its selected base hull, layout, paint treatment, and non-weapon module package.
- Build each faction's identity around engines, shielding, armor, sensors, repair, cargo, navigation, and support systems.
- Do not add new hull records until the exact ItemType 6 schema, valid SizeClass values, layout format, and asset references are checked against the original database.
- Do not add ItemType 8 ship builds or ItemType 10 technology unlocks until every referenced ShipId, ComponentId, and dependency is verified.
- Preserve all original records and assets. Use unique IDs only after scanning the full database for collisions.

## Faction fleet roster concepts

Each faction gets three planned hull roles: a light craft, a line craft, and a heavy/support craft. Names and roles below are original expansion concepts, not claims that these records already exist in-game.

| Faction | Light hull | Line hull | Heavy / support hull | Technology identity |
|---|---|---|---|---|
| T.C.L. | **Black Fly** — compact starter scout | Westland Runner — modular escort | Bydo Citadel Tender — repair and logistics carrier | Durable engines, field repair, modular utility bays |
| Venus Empire | Bloom Skiff — organic scout | Thorn Cruiser — adaptive line hull | Garden Ark — habitat and recovery carrier | Regenerative plating, bio-reactive shielding, organic sensor arrays |
| Mars People | Tide Dart — agile survey craft | Pelagic Guardian — support escort | Abyssal Ark — long-range support vessel | Efficient shields, sonar-like detection, energy-efficient drives |
| Kitsune Clans | Foxfire — fast courier/scout | Nine-Tail — precision escort | Moonveil — electronic-support cruiser | High agility, sensor masking, navigation and signal disruption |
| Dragon Clans | Wyrmlet — patrol craft | Ember Bastion — armored line hull | Worldscale — heavy command vessel | Reinforced armor, heat-resistant systems, high-capacity reactors |
| Reptilian Houses | Scale Runner — rugged scout | Stonejaw — durable escort | Iron Nest — maintenance carrier | Redundant systems, repair efficiency, impact-resistant structure |
| Gray Collective | Quiet Eye — sensor scout | Null Arc — stealth-support escort | Pale Monolith — research carrier | Long-range sensors, signature reduction, advanced power control |
| Saiyan Empire | Pod Fighter — modular light craft | Breaker — adaptable escort | Ascendant — heavy training/command hull | Replaceable modules, high-thrust engines, rapid field servicing |
| Freeza Empire | Frost Needle — standardized scout | Imperial Crest — line cruiser | Cold Throne — command carrier | Standardized components, efficient shields, centralized sensor suites |
| Gigas / Universe 2 | Prism Seed — small geometric probe | Tesseract — unusual mid-size hull | Infinite Spire — immense support structure | High-capacity power storage, spatial navigation, structural resilience |
| Felegios | Wayfinder — exploration scout | Star League Courier — trade escort | Horizon Haven — survey and logistics ship | Navigation, cargo handling, repair and exploration tools |
| Insectoids | Nymph — compact scout | Carapace — modular escort | Hive Bastion — distributed support carrier | Segmented armor, redundant power, modular service compartments |

## T.C.L. Black Fly — starter-craft design

- **Role:** first T.C.L. light scout; approachable, inexpensive, and easy to repair.
- **Visual:** compact angular navy hull, orange service markings, central spine, paired propulsion pods.
- **Gameplay identity:** balanced mobility and survivability; one utility slot reserved for a repair or sensor upgrade.
- **Starter status:** include it in the T.C.L. roster. Do not alter the global starting-ship setup (ItemType 101) until the owner chooses whether it is an additional selectable starter or replaces an existing starter.
- **Data status:** concept is approved; exact hull/build records and image references still require database verification.

## Faction technology progressions

The following are design-stage unlock ladders. They are intentionally limited to non-weapon ship systems.

### T.C.L. — Westland Industrial Network
1. Field Service Kit — basic repair efficiency.
2. Modular Power Coupler — improved energy distribution.
3. Reinforced Utility Frame — improved structural durability.
4. Westland Shield Projector — stronger defensive shielding.
5. Black Fly Mk. II Service Package — combined mobility and repair improvements.

### Venus Empire — Living Systems
1. Biofilm Plating — basic hull recovery.
2. Vascular Power Loop — efficient power routing.
3. Reactive Membrane — adaptive defensive shielding.
4. Spore-Sensor Array — improved detection range.
5. Bloom Regeneration Core — advanced repair support.

### Mars People — Pelagic Engineering
1. Pressure-Sealed Frame — improved durability.
2. Tidal Capacitor — efficient energy storage.
3. Current-Vector Drive — improved maneuverability.
4. Deep-Signal Sonar — improved detection.
5. Abyssal Shield Matrix — advanced shielding.

### Kitsune Clans — Foxfire Navigation
1. Whisper Sensors — improved detection.
2. Slipstream Drive — improved maneuverability.
3. Signal Veil — reduced detection signature.
4. Spirit Navigation Core — improved navigation and scanning.
5. Moonveil Support Suite — combined sensor and signature-management improvements.

### Dragon Clans — Forge Architecture
1. Scale-Weave Plating — improved durability.
2. Furnace-Regulated Reactor — improved thermal stability.
3. Wyrm-Core Capacitor — improved energy storage.
4. Ember Shielding — stronger defensive shielding.
5. Worldscale Structural Lattice — advanced durability.

### Reptilian Houses — Stonehold Engineering
1. Layered Carapace — improved durability.
2. Redundant Life-Support Bus — improved system reliability.
3. Field Patch Drones — improved repair efficiency.
4. Long-Haul Drive — improved endurance.
5. Iron Nest Maintenance Grid — advanced repair support.

### Gray Collective — Quiet Science
1. Passive Sensor Net — improved detection.
2. Low-Signature Coating — reduced detection signature.
3. Precision Power Regulator — improved energy efficiency.
4. Remote Survey Array — improved scanning.
5. Null Arc Research Core — combined sensor and power improvements.

### Saiyan Empire — Modular Advancement
1. Replaceable Utility Pod — modular service capacity.
2. High-Thrust Drive — improved acceleration.
3. Reinforced Cockpit Frame — improved durability.
4. Rapid-Cycle Capacitor — faster energy recovery.
5. Ascendant Adaptive Core — balanced mobility and power improvements.

### Freeza Empire — Imperial Standardization
1. Imperial Power Cell — improved energy capacity.
2. Standard Shield Emitter — reliable defensive shielding.
3. Precision Navigation Unit — improved navigation.
4. Unified Sensor Suite — improved detection.
5. Imperial Command Core — balanced shield, sensor, and power improvements.

### Gigas / Universe 2 — Geometric Systems
1. Prism Capacitor — high-capacity energy storage.
2. Tesseract Frame — improved structural durability.
3. Fold-Path Navigator — improved navigation.
4. Harmonic Shield Field — defensive shielding.
5. Infinite Spire Core — advanced power and structural support.

### Felegios — Star League Exploration
1. Survey Scanner — improved exploration scanning.
2. Wayfinder Drive — improved travel efficiency.
3. Cargo Stabilizer — improved cargo handling.
4. Cooperative Repair Bay — improved repair support.
5. Horizon Navigation Suite — advanced navigation and survey support.

### Insectoids — Chitin Accord
1. Segmented Carapace — improved durability.
2. Distributed Power Nodes — improved energy resilience.
3. Worker Repair Pods — improved repair efficiency.
4. Hive Sensor Web — improved detection.
5. Chitin Accord Service Grid — combined repair and structural support.

## Record mapping checklist

| Game record type | Intended use | Must be verified before implementation |
|---|---|---|
| ItemType 6 | Ship hull definitions | Required fields, valid size classes, layout/barrel fields, model and icon asset names |
| ItemType 8 | Ship builds / loadouts | Valid ShipId, BuildFaction, component IDs, coordinates, quality and modification ranges |
| ItemType 1 / 2 | Utility equipment | Exact component schema, compatible ship slots, balance ranges |
| ItemType 10 | Technology unlocks | ItemId references, faction IDs, price format, dependency graph |
| ItemType 18 | Encounter fleet compositions | Existing event links and valid ship-build references |
| ItemType 101 | Global starting setup | Existing starter list and user choice for Black Fly |

## Validation gates

1. Confirm the source database archive is available and matches Event Horizon 1.13.2.
2. Extract the complete database and inventory all ItemType 6, 8, 1, 2, 10, 18, and 101 records.
3. Build a reference map of existing hulls, images, components, faction IDs, and technology dependencies.
4. Select only verified in-game hull models and utility components.
5. Create new records with collision-free IDs and only schema-confirmed fields.
6. Validate every reference and dependency before rebuilding the legacy archive.
7. Independently decode the rebuilt archive and compare all untouched source records and assets.
8. Leave in-game testing to the user; never report it as passed without their confirmation.

## Current status

- The 12 faction definitions exist in the faction-only build.
- The roster names, technology identities, and non-weapon progression concepts are designed here.
- Ship hull records, utility equipment records, tech-tree records, fleet encounter links, custom art, and Black Fly starter integration are **not yet implemented**.
- The exact original source archive and extracted database were not present in the current working container during this continuation, so no database-dependent records have been fabricated.


## T.C.L. Jaws — Cybernetic Dune Worm

**Approved creature-ship concept:** Jaws is a colossal cybernetic dune worm built as a T.C.L. heavy assault organism. He is not a conventional ship with a jaw attached; his long segmented body, living organs, and cybernetic armour form one integrated battlefield creature.

- **Silhouette:** enormous sand-worm body with a broad reinforced head, a circular multi-layer jaw, segmented armour plates, and visible mechanical reinforcements along the spine and underside.
- **Cybernetic organs:** fictional nuclear-charged bio-reactor organs provide his internal power. They are represented as sealed, game-world energy organs and do not use real-world nuclear engineering.
- **Main attack — Devourer Bite:** Jaws lunges with his huge reinforced jaw to catch and disable or consume small enemy craft within his attack zone. This is his signature anti-small-ship attack.
- **Defence:** exceptionally high hull integrity and armour, reinforced segments, and strong resistance to sustained incoming damage. His immense bulk makes him slow to turn and less agile than ordinary ships.
- **Power identity:** T.C.L. nuclear technology is faction-specific. Jaws uses a fictional internal fusion-organ power system, not a generic upgrade available to other factions.
- **Battle role:** armoured predator / heavy assault unit. He absorbs pressure, controls space around his head, and punishes small craft that approach too closely.
- **Balance guardrail:** extreme durability is offset by low manoeuvrability, a large target profile, and a close-range signature attack. Devourer Bite must not be treated as a universal long-range weapon.

### Jaws' planned game-data package

| Record area | Planned content | Status |
|---|---|---|
| Hull / creature record | Large segmented cybernetic worm body and faction T.C.L. assignment | Design approved; schema and model reference unverified |
| Main attack | Devourer Bite, close-range anti-small-craft behaviour | Design approved; engine support unverified |
| Durability | Very high hull integrity and armour | Design approved; balance values not set |
| Power | Fictional nuclear-charged cybernetic organs | Design approved; equipment implementation unverified |
| Encounter fleets | T.C.L. heavy assault appearance where appropriate | Not implemented |
| Art / model | Original cybernetic dune-worm silhouette | Not created |

## T.C.L. Metal Black — Military Heavy Ship

Metal Black is a separate T.C.L. military design, not a militarized Black Fly. Its approved identity is a sleek black military hull using T.C.L.-exclusive twin fusion engines, reinforced aluminium armour, a Thermonuclear Ray, and either a Nuclear Missile System or the experimental Black Hole Missile. These remain fictional game technologies; no real-world weapon specifications are part of the design.

Planned technology progression:
1. Fusion Engine Mk I.
2. Reinforced Aluminium Armour.
3. Thermonuclear Ray.
4. Nuclear Missile System.
5. Experimental Black Hole Missile.

Metal Black and Jaws have distinct roles: Metal Black is a purpose-built military combat ship; Jaws is a living cybernetic siege predator.
