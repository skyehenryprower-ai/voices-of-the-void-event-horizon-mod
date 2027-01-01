# Faction JSON Patch Validation

Target: Event Horizon: Space RPG 1.13.2  
Audit date: 2027-01-01

## Result

The 12 standalone ItemType 14 faction records were checked against the supplied RetroMod source archive.

- All 12 JSON records parse.
- All 12 records use the observed ItemType 14 field shape: `ItemType`, `Id`, `Name`, `Color`.
- All 12 IDs are unique within the patch.
- None collide with the 10 existing ItemType 14 IDs in RetroMod: 17, 18, 19, 20, 101, 106, 140, 2043, 5055, 15334.
- All color values are valid six-digit hexadecimal colors.
- Optional faction distance values were omitted rather than guessed.
- No unsupported diplomacy or named-home-star fields were added.

## Faction records

| ID | Faction | Color |
|---:|---|---|
| 720001 | T.C.L. | #123B66 |
| 720002 | Venus Empire | #9E315A |
| 720003 | Mars People | #3F9EA8 |
| 720004 | Kitsune Clans | #D98A35 |
| 720005 | Dragon Clans | #8D4A2F |
| 720006 | Reptilian Houses | #647A3B |
| 720007 | Gray Collective | #8996A5 |
| 720008 | Saiyan Empire | #D8A52B |
| 720009 | Freeza Empire | #8156B7 |
| 720010 | Giygas Rift Entity | #B52B42 |
| 720011 | Felegios | #2A8D8A |
| 720012 | Insectoids | #6C842C |

## Giygas compatibility note

ID 720010 is retained as a faction-record placeholder for compatibility with the existing project data. The intended design is a unique red cosmic-ghost encounter, not a conventional fleet or ordinary shop faction. The correct encounter linkage still requires confirmation against supported 1.13.2 records.

## Scope boundary

This validation covers faction JSON structure and ItemType 14 ID collisions only. It does not establish that the factions appear in campaign selection or have fleets, ships, technology, diplomacy, home-star placement, economy, or encounter behavior.

The companion ZIP `Voices_of_the_Void_Faction_JSON_Patch_1.13.2.zip` contains the 12 JSON records, manifest and this validation report. It is a source-data patch, not an installable compiled `.ehmod`.

No in-game test has been performed.
