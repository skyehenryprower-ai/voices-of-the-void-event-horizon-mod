# Complete Faction Craft, Weapons, Defence, Propulsion & Fuel Expansion
## Event Horizon: Space RPG 1.13.2 — Voices of the Void / T.C.L. Expansion

**Status:** implementation-ready design catalogue; **not yet an in-game package**. This expands the existing faction fleet and technology catalogue. The original `retromod` archive and its compatible legacy encoder/decoder are still required before these concepts can be safely converted into real ItemType records and packaged as an `.ehmod`.

## Global design rules

- Every faction receives its own visual language, propulsion family, power/fuel economy, defensive equipment and weapon family.
- Weapons are fictional game equipment. Values such as damage, energy draw, range, cooldown and mass must be balanced against the actual 1.13.2 component schema; no unsupported fields are assumed here.
- Ship tiers: **I** scout/interceptor, **II** escort/line ship, **III** heavy/support, **IV** capital/specialist. A role can be filled by a hull of a different size if the game schema requires it.
- Each fleet should include a light craft, patrol/escort, line combatant, heavy combatant, carrier/support vessel, logistics/exploration vessel and a faction signature capital ship.
- Fuel names below are fictional in-game resources, not real-world fuel recipes. No real-world reactor, weapon or hazardous-material construction details are intended.
- T.C.L. technology is exclusive. Do not distribute Crystal Uranium, Twin Fusion Drive, Thermonuclear Ray, Nuclear Missile System, Solar-Nuclear Booster, Black Hole Missile System or Cybernetic Nuclear Organ to other factions.

---

# 1. T.C.L. — Nuclear-Crystal Military Engineering
**Palette:** midnight navy, charcoal, warning orange, restrained white markings. **Design:** nuclearpunk, rugged rebel engineering, black military hulls and exposed service panels.

### Craft
1. **Black Talon** — fast interceptor; twin Thermonuclear Ray mounts, tracking sensor and compact Twin Fusion Drive.
2. **Black Fly** — compact utility/scout craft; cargo and survey fittings, inexpensive to maintain.
3. **Westland Runner** — modular escort and convoy ship; flexible utility bays and field-service capacity.
4. **Metal Black** — dedicated heavy warship; reinforced aluminium armour, Thermonuclear Ray batteries and selectable missile fit.
5. **Meteor Pod** — expendable-looking but recoverable high-speed strike/support pod; compact guidance and protected pilot cell.
6. **Jaws Dune Eater** — colossal cybernetic close-range assault organism; segmented reinforced armour, high durability and slow turning.
7. **Space Pyramid** — super-heavy siege capital; forward Solar Death Ray, Hydra Black Hole Missile batteries and Solar-Nuclear Booster.

### Weapons
- **Thermonuclear Ray:** standard T.C.L. energy cannon; reliable general-purpose damage.
- **Twin Ray Array:** paired rapid energy mounts for Black Talon and escort hulls.
- **Nuclear Missile System:** heavy guided ordnance for Metal Black and larger hulls.
- **Hydra Black Hole Missile:** rare experimental capital-ship payload; long reload and high strategic cost.
- **Solar Death Ray:** Pyramid-only forward siege weapon; slow traverse, high energy demand and strong frontal specialization.
- **Devourer Bite:** Jaws-only fictional close-range hull attack; short reach, high impact and limited firing opportunity.

### Defence
- **Reinforced Aluminium Armour:** baseline T.C.L. hull protection.
- **Layered Blackplate:** heavier modular armour for Metal Black and Pyramid.
- **Crystal-Field Screen:** energy-consuming shield layer; protects against sustained incoming fire.
- **Emergency Bulkhead Grid:** temporary damage-control bonus after hull integrity falls below a threshold.
- **Jaws Segment Regeneration:** slow repair between engagements; not an instant combat heal.

### Engines, power and fuel
- **Twin Fusion Drive:** standard high-output T.C.L. propulsion.
- **Solar-Nuclear Booster:** Pyramid-class high-output propulsion; heavy, expensive and heat-limited.
- **Crystal Uranium Power Cell:** T.C.L.-exclusive high-capacity power source.
- **Crystal Uranium Fuel Cell:** faction fuel item for long-duration operation; rare and costly.
- **Emergency Reactor Reserve:** limited reserve power for shields, sensors or escape propulsion.

---

# 2. Venus Empire — Living Systems
**Palette:** deep crimson, bruised violet, bone-white and bioluminescent green. **Design:** predatory organic spacecraft, layered membranes, vascular conduits and asymmetrical growths.

### Craft
1. **Sporeling** — tiny reconnaissance organism with a spore-sensor crown.
2. **Thorn Dart** — quick interceptor with a narrow thorn-shaped prow.
3. **Brood Skiff** — light troop/worker transport with protected internal chambers.
4. **Cyst Hauler** — cargo and resource carrier with sealed organic pods.
5. **Bloom Cruiser** — adaptable line ship with broad petal-like armour plates.
6. **Maw Carrier** — heavy carrier that deploys small biological drones.
7. **Overgrowth Ark** — capital habitat and fleet recovery organism.

### Weapons
- **Thorn Lance:** focused organic energy projectile.
- **Sporeburst Projector:** dispersal-style area-denial game weapon; low direct impact, temporary sensor disruption.
- **Vine Snare Emitter:** short-duration movement-control effect.
- **Corrosive Sap Bolt:** slow, persistent damage-over-time game effect.
- **Bloom Pulse:** defensive-support pulse that interrupts nearby hostile targeting.

### Defence
- **Biofilm Plating:** self-sealing light armour.
- **Reactive Membrane:** changes resistance profile after repeated hits.
- **Spore Decoy Cloud:** breaks target locks for a short interval.
- **Bloom Regeneration Core:** gradual out-of-combat repair.
- **Rooted Shield Mantle:** strong frontal/side protection with reduced agility.

### Engines, power and fuel
- **Vascular Pulse Drive:** organic propulsion with efficient cruising.
- **Tendril Vector Thrusters:** fine manoeuvring for small craft.
- **Nutrient Gel Cells:** faction fuel and biological maintenance supply.
- **Photosynthetic Reserve:** slow auxiliary recharge near suitable stars.
- **Bloom Heart Reactor:** heavy-ship power core.

---

# 3. Mars People — Pelagic Engineering
**Palette:** sea-glass cyan, deep blue, pearl and coral orange. **Design:** cephalopod-inspired pressure hulls, rounded pods, flowing fins and luminous communication nodes.

### Craft
1. **Bubble Scout** — compact survey pod with panoramic sensor dome.
2. **Tentacle Skimmer** — agile interceptor with articulated manoeuvring fins.
3. **Reef Courier** — small passenger and message craft.
4. **Abyss Explorer** — long-range survey vessel with reinforced pressure hull.
5. **Pelagic Guardian** — defensive line escort.
6. **Coral Habitat** — mobile repair, resupply and civilian-support ship.
7. **Deepcurrent Ark** — large exploration and diplomatic capital vessel.

### Weapons
- **Tidal Pulse Cannon:** controlled energy pulse with stable accuracy.
- **Pressure Wave Projector:** short-range defensive knockback effect.
- **Arc Current Emitter:** chained energy effect against clustered targets.
- **Reefguard Turret:** automated close-defence mount.
- **Deepcurrent Beam:** heavy precision weapon for capital hulls.

### Defence
- **Pressure-Sealed Frame:** robust structural protection.
- **Abyssal Shield Matrix:** stable broad-coverage energy defence.
- **Current-Shear Screen:** reduces incoming projectile effectiveness.
- **Bubble Decoy Field:** creates false sensor returns.
- **Coral Repair Lattice:** slow allied-ship repair support.

### Engines, power and fuel
- **Current-Vector Drive:** smooth high-efficiency propulsion.
- **Tentacle Vector Thrusters:** precise low-speed manoeuvring.
- **Tidal Capacitor:** stores power for shields and short bursts.
- **Brine-Ion Cells:** faction fuel resource.
- **Abyssal Thermal Core:** heavy-ship long-duration power.

---

# 4. Kitsune Clans — Foxfire Navigation
**Palette:** warm ivory, vermilion, midnight blue and foxfire turquoise. **Design:** elegant crescent hulls, swept fins, lantern-like lights and tail-inspired engine vanes.

### Craft
1. **Emberwing** — fast interceptor with a narrow crescent profile.
2. **Foxfire Courier** — high-speed diplomatic and message craft.
3. **Wayfinder** — scout with extended passive sensors.
4. **Copperleaf Trader** — lightly defended commerce vessel.
5. **Moonveil Frigate** — stealth-support line escort.
6. **Nine-Tail Embassy** — diplomatic command and fleet coordination ship.
7. **Lantern Ark** — large exploration, rescue and mobile habitat vessel.

### Weapons
- **Foxfire Needle:** precise low-signature energy shot.
- **Lantern Burst:** brief multi-projectile defensive weapon.
- **Mirage Projector:** creates decoy signatures and disrupts target tracking.
- **Moon Arc Emitter:** curved-area energy effect.
- **Tailwind Lance:** capital-grade precision beam with a deliberate charge cycle.

### Defence
- **Signal Veil:** reduces detection and targeting reliability.
- **Whisper Screen:** short-duration defensive field.
- **Mirage Decoy Array:** launches false sensor signatures.
- **Moonveil Shield:** balanced energy protection.
- **Spirit Navigation Core:** improves evasion and route planning; not a shield.

### Engines, power and fuel
- **Slipstream Drive:** high-mobility propulsion.
- **Foxfire Vector Thrusters:** rapid lateral correction.
- **Moonstone Capacitor:** stores energy for brief acceleration or defence.
- **Lumen Cells:** faction fuel resource.
- **Wayfinder Resonance Core:** efficient long-range power system.

---

# 5. Dragon Clans — Forge Architecture
**Palette:** jade, bronze, dark stone and ember gold. **Design:** monumental armoured silhouettes, layered scale plates, furnace-like engine housings and temple geometry.

### Craft
1. **Scalelet** — armoured patrol interceptor.
2. **Wyrmwing** — fast escort with swept wing-like armour.
3. **Stonewake** — rugged survey and patrol vessel.
4. **Jade Pilgrim** — long-range exploration craft.
5. **Elder Scale Cruiser** — heavily protected line ship.
6. **Sky-Temple** — mobile command and repair fortress.
7. **Worldcoil Ark** — enormous capital habitat and fleet anchor.

### Weapons
- **Ember Cannon:** dependable energy weapon.
- **Furnace Lance:** slower high-impact beam.
- **Scale Shard Battery:** defensive close-range projectile array.
- **Roarwave Projector:** short-range area disruption.
- **Elder Flame Array:** heavy broadside energy battery.

### Defence
- **Scale-Weave Plating:** layered structural armour.
- **Ember Shielding:** heat-tolerant energy barrier.
- **Worldscale Lattice:** heavy structural reinforcement.
- **Ancient Ward Field:** slow-recharging high-capacity shield.
- **Stoneheart Bulkheads:** improved resistance to internal system damage.

### Engines, power and fuel
- **Wyrm-Core Drive:** durable propulsion with strong acceleration.
- **Furnace-Regulated Reactor:** stable heavy-ship power.
- **Emberstone Fuel:** faction fuel resource.
- **Thermal Reserve Cell:** auxiliary power for shields and weapons.
- **Worldcoil Core:** capital-ship power source.

---

# 6. Reptilian Houses — Stonehold Engineering
**Palette:** sand, olive, iron, rust and muted amber. **Design:** practical modular hulls, layered plates, exposed service rails and redundant systems.

### Craft
1. **Silt Runner** — compact rugged scout.
2. **Bastion Patrol** — defensive interceptor.
3. **Mire Hauler** — cargo and salvage vessel.
4. **Sunstone Surveyor** — durable exploration craft.
5. **Ironback Cruiser** — armoured line ship.
6. **Cairn Carrier** — repair and logistics carrier.
7. **Oldblood Foundry Ship** — mobile construction and industrial support capital.

### Weapons
- **Stonebolt Cannon:** dependable kinetic-style game projectile.
- **Sunspike Emitter:** accurate energy weapon.
- **Bastion Turret:** automated defensive mount.
- **Mirefield Disruptor:** temporary sensor and mobility interference.
- **Ironback Broadside:** heavy multi-mount battery.

### Defence
- **Layered Carapace:** modular armour.
- **Redundant Life-Support Bus:** protects crew systems from single-system failure.
- **Field Patch Drones:** gradual repair support.
- **Dust Screen:** reduces incoming targeting accuracy.
- **Iron Nest Grid:** improves nearby allied repair and resupply.

### Engines, power and fuel
- **Long-Haul Drive:** efficient endurance propulsion.
- **Stonehold Thruster Pack:** durable manoeuvring system.
- **Geothermal Cells:** faction fuel resource.
- **Redundant Power Bus:** backup distribution.
- **Oldblood Industrial Core:** heavy-ship power source.

---

# 7. Gray Collective — Quiet Science
**Palette:** pearl grey, cold white, graphite and faint blue. **Design:** smooth discs, ellipsoids, spheres, clean seams and minimal visible machinery. UFO imagery is an artistic motif only, not evidence of extraterrestrial technology.

### Craft
1. **Orb Probe** — tiny autonomous sensor craft.
2. **Lenticular Scout** — disc-shaped reconnaissance craft.
3. **Quietus** — low-signature interceptor.
4. **Parallax Surveyor** — long-range observation ship.
5. **Asterion Transport** — protected personnel and equipment carrier.
6. **Continuum Researcher** — mobile science and support vessel.
7. **Stillpoint Array** — large command/research platform.

### Weapons
- **Null Arc Emitter:** controlled energy discharge.
- **Focused Light Projector:** precision long-range weapon.
- **Vector Pulse:** brief directional impulse effect.
- **Drone Intercept Beam:** close-defence automated emitter.
- **Singularity Lens:** heavy fictional energy weapon with a long recharge.

### Defence
- **Low-Signature Coating:** reduces detection.
- **Null Arc Screen:** disrupts incoming targeting systems.
- **Phase-Offset Shield:** intermittent high protection with recharge gaps.
- **Remote Decoy Orb:** autonomous false target.
- **Precision Regulator:** improves shield and power efficiency.

### Engines, power and fuel
- **Silent Vector Drive:** low-signature propulsion.
- **Inertial Trim Thrusters:** precise control.
- **Zero-Point Analogue Cell:** fictional faction power/fuel item.
- **Cold Plasma Reserve:** auxiliary power.
- **Continuum Core:** heavy research-vessel reactor.

---

# 8. Saiyan Empire — Modular Advancement
**Palette:** dark charcoal, white ceramic, burnt orange and steel. **Design:** rugged pods, exposed modular brackets, compact cockpits and replaceable equipment.

### Craft
1. **Attack Ball** — compact single-pilot assault pod.
2. **Raider Pod** — fast modular interceptor.
3. **Drop Capsule** — rugged insertion and cargo craft.
4. **Scouter** — reconnaissance and communications craft.
5. **Warrior Transport** — squad transport with defensive mounts.
6. **Saiyan Bastion** — heavy line ship with replaceable modules.
7. **Frontier Convoy** — mobile logistics and command vessel.

### Weapons
- **Burst Ki Projector:** compact energy weapon.
- **Heavy Ki Cannon:** slower high-impact energy shot.
- **Pod Missile Rack:** limited-capacity guided game ordnance.
- **Scouter Target Beam:** precision targeting support.
- **Bastion Pulse Battery:** heavy defensive/offensive energy mounts.

### Defence
- **Reinforced Cockpit Frame:** pilot-cell protection.
- **Replaceable Armour Pod:** modular hull defence.
- **Impact Buffer Field:** reduces burst damage.
- **Emergency Eject Capsule:** crew escape/rescue game component.
- **Rapid-Cycle Barrier:** short-duration shield with frequent recharge.

### Engines, power and fuel
- **High-Thrust Drive:** strong acceleration.
- **Pod Vector Thrusters:** agile local manoeuvring.
- **Capsule Fuel Packs:** faction fuel resource.
- **Rapid-Cycle Capacitor:** burst power reserve.
- **Ascendant Adaptive Core:** high-tier modular power system.

---

# 9. Freeza Empire — Imperial Standardization
**Palette:** polished ivory, violet, black and cold silver. **Design:** consistent factory-built hulls, smooth aerodynamic forms, clean purple energy nodes and precise imperial insignia.

### Craft
1. **Glider** — compact patrol interceptor.
2. **Orbital Shuttle** — personnel and cargo transfer craft.
3. **Enforcer** — standard combat escort.
4. **Imperial Lander** — protected deployment transport.
5. **Command Cruiser** — main line ship.
6. **Garrison Carrier** — fleet support and deployment carrier.
7. **Imperial Dreadnought** — capital command and heavy combat hull.

### Weapons
- **Imperial Beam:** standardized energy cannon.
- **Violet Lance:** precise high-output beam.
- **Crescent Volley:** multi-shot medium weapon.
- **Enforcer Turret:** automated close-defence mount.
- **Dreadnought Core Beam:** capital-grade forward weapon.

### Defence
- **Standard Shield Emitter:** common imperial barrier.
- **Ceramic Alloy Armour:** consistent hull protection.
- **Command Deflection Grid:** improves nearby allied defence.
- **Imperial Decoy Suite:** standardized counter-targeting system.
- **Citadel Barrier:** heavy capital shield.

### Engines, power and fuel
- **Imperial Vector Drive:** standardized propulsion.
- **Precision Attitude Thrusters:** accurate formation control.
- **Imperial Energy Cells:** faction fuel resource.
- **Unified Power Regulator:** common power-management component.
- **Command Core:** capital-ship power and coordination module.

---

# 10. Gigas / Universe 2 — Giygas Rift Entity
**Role:** rare cosmic-horror boss encounter, not a conventional empire fleet. Replace the former clean geometric-construct identity with a terrifying red, ghostlike cosmic presence inspired by the visual mood of Giygas in *EarthBound / Mother 2*. This is an original game encounter interpretation, not a literal recreation of the character.

### Visual redesign
- **Core silhouette:** an immense, floating, half-formed apparition suspended in a red-black spatial rupture. Its outline should feel almost humanoid at a distance, but never resolve into an ordinary person or a normal spacecraft.
- **Colour:** saturated blood-red and hot crimson energy, black void shadows, occasional pale pink-white flashes and sparse cold-violet edges. Avoid the former indigo geometric palette as the dominant look.
- **Surface:** turbulent cloudlike layers, translucent ghost veils, warped ripples and irregular luminous bands. No conventional metal plating, cockpit, wings or engine nacelles.
- **Face / focal feature:** an indistinct mask-like suggestion formed by negative space and light, not a detailed realistic face. Keep it uncanny, abstract and readable at small game scale.
- **Scale:** the entity should dwarf ordinary ships. The encounter arena can show only part of its full presence, with the rest fading into a rift or off-screen.
- **Motion language:** slow drifting, impossible turns, pulsing distortion and brief phase-like flickers. Its movement should feel supernatural rather than mechanically propelled.
- **Encounter presentation:** use a darkened starfield, red spatial distortion and a small number of floating fragments or echoes. The environment should communicate a singular anomaly, not a populated faction system.

### Encounter forms / phases
1. **Distant Echo** — a remote apparition visible through the rift; mostly a sensor and atmosphere event, establishing the threat.
2. **Red Apparition** — the entity becomes visible as a large spectral presence. Its outline shifts and the surrounding space ripples.
3. **Cosmic Distortion** — the silhouette breaks into overlapping red veils and false positions; the player must read the encounter cues rather than fight a normal ship.
4. **Rift Heart** — final encounter state, with a concentrated luminous core surrounded by a vast ghostlike outline. End the encounter through the game's supported boss/event resolution system.

### Encounter abilities (fictional gameplay effects)
- **Rift Pulse:** broad, clearly telegraphed energy shockwave; primarily an area-control boss move.
- **Red Echoes:** creates temporary false sensor contacts and decoy silhouettes.
- **Spatial Veil:** briefly obscures the entity's exact position.
- **Dread Field:** applies a temporary sensor/handling penalty to nearby player craft.
- **Reality Flare:** a slow, high-visibility burst that gives the player a clear warning window.
- **Phase Shift:** relocates the encounter target between supported positions or phases; never assume unsupported teleport mechanics.

### Encounter-only equipment and rewards
- **Rift Shard:** rare research/collection reward, not ordinary fuel.
- **Echo Lens:** sensor component concept that detects false contacts.
- **Phase-Scarred Plating:** optional cosmetic or defensive salvage reward if the game supports it.
- **Red Veil Residue:** encounter resource for research or crafting, not a real-world material.

### Integration rules
- Do not give this entity a conventional seven-ship faction fleet, ordinary shop stock or routine patrol spawns.
- Treat it as a unique boss/space-monster encounter with dedicated event fleet and encounter-stage records only if the actual game schema supports them.
- Do not assume a boss health bar, phase scripting, arena effects, teleportation or custom shaders exist. Map the concept onto verified Event Horizon 1.13.2 event and component capabilities.
- Keep the original Gigas / Universe 2 faction ID reserved until the source archive reveals whether it is better represented as a faction, a unique encounter, or both.
- Preserve the recognizable red cosmic-ghost horror mood without copying exact game sprites or artwork.

---

# 11. Felegios — Star League Exploration
**Palette:** teal, ivory, copper and soft gold. **Design:** practical long-range survey ships, modular cargo rings, clear navigation lights and repair-friendly hulls.

### Craft
1. **Tern Scout** — light survey interceptor.
2. **Beacon Runner** — fast communications craft.
3. **Wayline Surveyor** — exploration and mapping vessel.
4. **League Freighter** — modular cargo carrier.
5. **Mutual Aid Tender** — repair, rescue and resupply ship.
6. **Concord Cruiser** — defensive line escort.
7. **Star League Habitat** — large civilian support and command ark.

### Weapons
- **Beacon Pulse:** low-cost defensive energy weapon.
- **Wayline Repeater:** reliable escort cannon.
- **Copper Arc Turret:** close-defence mount.
- **Concord Lance:** heavy precision weapon.
- **Survey Drone Screen:** deployable defensive drones.

### Defence
- **Cooperative Shield Mesh:** shares limited defence with nearby allies.
- **Cargo-Bay Bulkheads:** protects logistics modules.
- **Beacon Decoy Buoys:** false navigation and sensor signals.
- **Mutual Aid Repair Drones:** allied repair support.
- **Horizon Barrier:** heavy balanced shield.

### Engines, power and fuel
- **Wayfinder Drive:** efficient long-range propulsion.
- **Beacon Vector Thrusters:** reliable manoeuvring.
- **Surveyor Fuel Cells:** faction fuel resource.
- **Cargo Stabilizer Capacitor:** protects power stability during heavy cargo loads.
- **Horizon Navigation Core:** high-tier exploration power system.

---

# 12. Insectoids — Chitin Accord
**Palette:** dark emerald, amber, bronze and black. **Design:** segmented shells, hexagonal structures, clustered sensor nodes and modular worker/guardian craft.

### Craft
1. **Scoutling** — tiny fast reconnaissance craft.
2. **Hex Skitter** — agile interceptor with multiple small thrusters.
3. **Chitin Tender** — repair and supply craft.
4. **Brood Transport** — protected personnel/worker carrier.
5. **Amber Surveyor** — exploration and resource scanner.
6. **Hive Bastion** — defensive line carrier.
7. **Accord Mothership** — large command, production-support and habitat vessel.

### Weapons
- **Mandible Pulse:** compact close-range energy cannon.
- **Amber Spitter:** slow projectile with a brief disruption effect.
- **Hex Needle Array:** precise multi-mount light weapon.
- **Hiveguard Turret:** automated defensive mount.
- **Brood Resonance Beam:** heavy coordinated energy weapon.

### Defence
- **Segmented Carapace:** layered modular armour.
- **Distributed Shield Nodes:** multiple small defensive emitters.
- **Chitin Repair Pods:** replaceable repair modules.
- **Hive Sensor Web:** shared detection and warning.
- **Broodguard Screen:** protective field for nearby allied craft.

### Engines, power and fuel
- **Hex-Swarm Drive:** distributed propulsion.
- **Skitter Vector Thrusters:** multi-axis manoeuvring.
- **Amber Nutrient Cells:** faction fuel resource.
- **Distributed Power Nodes:** resilient power distribution.
- **Accord Hive Core:** capital-ship power and coordination.

---

## Shared component families to map to actual game records

These are conceptual component categories, not assumed schema names:

| Component family | Required fields to verify in the real schema |
|---|---|
| Weapon | identifier, display name, faction ownership, mass, energy use, cooldown, range, damage/effect, sprite/model reference |
| Armour | identifier, mass, protection value/type, durability, sprite/model reference |
| Shield | identifier, power draw, capacity, recharge, coverage/arc if supported |
| Engine | identifier, mass, thrust/acceleration, energy or fuel use, sprite/model reference |
| Fuel / power cell | identifier, stack/quantity rules, capacity or energy value, faction shop/unlock links |
| Hull | identifier, size, mass, hardpoint layout, component coordinates, sprite/model reference |
| Ship build | hull reference, installed component references, faction ownership, unlock and cost references |
| Technology unlock | identifier, prerequisite references, unlock target, research cost/time if supported |

## Implementation checklist

1. Restore the original `retromod` archive or provide the latest complete `.ehmod` plus editable source.
2. Inspect the actual legacy file format, GUID, ItemType schemas, component examples, sprite atlas and asset naming.
3. Convert this catalogue into valid faction-owned weapon, armour, shield, engine, fuel, hull, ship-build and technology records using only verified fields.
4. Assign unique IDs and validate every cross-reference.
5. Build the hull hardpoints and install components in valid positions.
6. Add faction shop inventory, research prerequisites, costs and encounter fleets only where the real format supports them.
7. Package using the compatible legacy encoder; do not substitute a modern editor-fork encryption scheme.
8. Verify archive integrity and record-level references. Do not claim in-game validation; the user performs Android emulator testing.

**Current blocker:** the repository has design/source documentation, but not the original legacy archive needed to make these actual game records. This catalogue is a complete faction equipment and craft design pass, not a claim that the ships are already selectable in-game.
