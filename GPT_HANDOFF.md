# GPT Handoff — Event Horizon: Space RPG Mod

This file is the working brief for the next ChatGPT/GPT profile continuing this project. Read this before making changes.

## 1. Project identity and target

- GitHub repository: https://github.com/skyehenryprower-ai/voices-of-the-void-event-horizon-mod
- Game: **Event Horizon: Space RPG**
- Target version: **1.13.2**
- The repository name is a project label; do not confuse the game with another title.
- The user wants a usable mod package, not just a tutorial or design discussion.
- The user plays on Android and wants to download the finished package from GitHub because the ChatGPT Android app's file downloads are not working.
- The user will perform the emulator/game test manually. Do not claim an in-game test has passed.

## 2. Critical truthfulness / current status

The repository has design and build-note documents, but **there is no verified playable mod binary published in this repository**. Do not tell the user that a .mod file, release asset, or completed build exists unless you can locate the actual binary and verify it.

Some older repository documentation may claim that a rebuilt archive was generated, parsed, or contains a stated number of records/assets. Treat those claims as **unverified historical notes** until you independently inspect the actual source archive and a real output file. Do not repeat counts, validation claims, or checksums without reproducing them.

The user previously attached an archive named `retromod`. It may be available as a current-conversation attachment in the working session. Locate and inspect that exact attachment; do not substitute a guessed file or create a fake package. If unavailable, tell the user plainly and ask them to attach it again.

Before implementation:
1. Identify the archive format from its bytes, not its extension or filename.
2. Make a safe working copy and preserve the original.
3. Inspect its contents and determine the actual mod schema, assets, and version compatibility.
4. Keep a change log and validate every modified record.
5. Build a package only in the exact format the game expects.
6. Verify that the output file exists, has a plausible size, and can be reopened/parsed.
7. Publish the real binary to GitHub only if an upload path is available. A repository ZIP containing only documentation is **not** a mod download.

Never invent download URLs, assets, test results, file sizes, or checksums. If GitHub binary upload is unavailable, explain the limitation and investigate a supported alternative rather than pretending the file was uploaded.

## 3. Main objective

Complete the T.C.L. and wider species/faction expansion for Event Horizon 1.13.2. Preserve the original mod and existing content. Integrate the new content into the actual game data wherever the file format supports it.

The user wants the work carried through as far as possible in one coherent pass, with a finished package for their own manual testing. They do not want a long beginner programming lesson.

## 4. Factions and lore requirements

### T.C.L. — central player faction
- Name: **T.C.L.**
- Visual identity: dark navy blue and orange.
- Theme: nuclearpunk / futuristic wasteland rebels; resourceful, industrial, independent.
- Home star is always called **Urth** for the setting's lore.
- Main stronghold/capital outside Urth is named after the ruined space citadel associated with the destruction of the Bydo Empire in the R-Type setting: **Bydo Citadel**.
- Friendly/close relations: Mars People and Kitsune.
- Dragons: allied or peaceful unless attacked.
- Defensive AI should be strongly inclined to protect its territory and hesitate before attacking peaceful neighbors; express this through supported game mechanics, not unsupported claims.
- Economy/trade: broad selection of nuclear-themed goods, industrial supplies, repair parts, and older ship equipment, but only implement items that exist in or can be validly represented by the game.

### Other requested factions/species
- Venus Empire — aggressive colonization/xenomorph-inspired empire, based on the user's Metal Slug 6 reference.
- Mars People — squid/octopus-like aliens; peaceful and close allies of T.C.L.
- Kitsune Clans — close T.C.L. allies.
- Dragon Clans — allies/peaceful unless attacked.
- Reptilian Houses.
- Gray Collective.
- Saiyan Empire — weaker/less advanced members compensate with tools and technology.
- Freeza Empire — cold, calculating alien empire; diplomacy should reflect user lore without inventing unsupported mechanics.
- Gigas / Universe 2.
- Felegios — preserve this user spelling. A Felegian Star League concept was proposed, but treat details as original design ideas, not established canon.
- Insectoids — a Chitin Accord concept was proposed; treat details as original design ideas, not established canon.

Do not silently delete or replace existing factions. Inspect the archive first and preserve its original records.

## 5. Ships and visual content requested

The user requested ship sprites/layouts and visual integration using existing in-game weapons/equipment where supported. Prioritize actual compatibility over decorative mockups.

Named ship concepts:
- **Black Fly** — T.C.L. destroyer concept inspired by Metal Black.
- **Space Pyramid** — large heavy-duty arrowhead/pyramid-shaped vessel; user described a large solar-beam-like signature visual and drones/missile pods as fictional game features. Do not optimize real-world weapons; this is game art/worldbuilding only.
- **Jaws Dune Eater** — weaponized giant worm/monster-inspired destroyer, based on the boss concept from Super Turrican.
- **Meteor Pod** — inspired by the meteor pods from Metal Slug 6.
- **Bydo Hunter** — orange xenomorph-like ship/item concept; the user says a ship called Hunter already exists in the mod. Inspect existing records before adding or renaming anything.

Use original or copyright-safe art. If exact franchise-derived assets cannot be used, make distinct original designs that preserve the broad visual direction without copying protected artwork. The user asked for ship designs to feel consistent with their source inspirations and plausible as science-fiction spacecraft.

## 6. Implementation priorities

Work in this order, adapting to the actual archive schema:

1. Inspect and document archive structure and game version compatibility.
2. Map the real faction, ship, item, sprite, economy, diplomacy, star/system, and campaign-start schemas.
3. Preserve original content and make a reproducible backup.
4. Add faction records only using fields confirmed by the actual schema.
5. Add faction-specific ships, equipment, item/shop entries, and sprites where the schema supports them.
6. Add star/system placement and home-star lore only if the game supports those fields. If not, clearly document the limitation and do not fake it.
7. Add diplomacy/AI behavior and campaign faction selection only if actual supported fields or scripts exist. Otherwise explain what is unsupported and what would be needed.
8. Validate syntax, references, IDs, sprite dimensions/formats, and archive integrity.
9. Produce a concise build report with exact files changed and checks performed.
10. Publish the actual binary package to GitHub if possible, with clear install notes. The user performs the in-game test.

## 7. User workflow and communication

- The user is not a programmer and prefers a finished result over instructions.
- Keep explanations simple and concise.
- Do not ask the user to run code or perform many development steps.
- The user specifically reserves game/emulator testing for themselves; do not claim to have tested in-game.
- The user needs a direct GitHub download path because ChatGPT app downloads are failing.
- If a blocker genuinely requires the user, ask only for the one necessary thing (for example, re-uploading the original archive if it is not available).
- Clearly distinguish implemented features, structurally validated features, and unimplemented design goals.

## 8. Repository hygiene

Keep these documents accurate and synchronized:
- `README.md` — project overview, current status, installation/download status.
- `DESIGN.md` — lore and design specification.
- `BUILD_REPORT.md` — reproducible facts about the current build only.
- This file — handoff instructions for the next GPT profile.

Never mark a feature complete just because it appears in a design document. Never label documentation-only ZIP downloads as playable mod packages.
