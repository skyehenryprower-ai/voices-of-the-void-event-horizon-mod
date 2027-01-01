# Latest Uploaded Package Audit

Audit date: 2027-01-01  
Target: Event Horizon: Space RPG 1.13.2  
Input: `Voices_of_the_Void_TCL_Expansion_1.13.2_all_factions_boosted.ehmod`

## Container and metadata

- File size: 21,102,329 bytes
- SHA-256: `47b68f99a6e83bd247b21bb470598c36d256030948e4bc0bc62b714aed86cd92`
- Container: legacy XOR-obfuscated zlib format
- Decoded payload: 23,863,407 bytes
- Mod name stored in the archive: `Voices of the Void - TCL Expansion`
- Mod GUID stored in the archive: `facb1cfe-e645-40bb-afc7-f3a261b51154`

The file is not a ZIP archive. The legacy container was decoded successfully, and the internal record stream reached its end cleanly.

## Parsed inventory

- 1,856 total records
- 1,630 JSON records; all parsed successfully
- 226 embedded image assets
- 22 faction records: 10 pre-existing plus the 12 expansion factions
- 112 ship records
- 210 ship-build records
- 281 component records
- 313 technology records
- Global settings (ItemType 100) and starting-game settings (ItemType 101) are present

The 12 expansion faction IDs 720001–720012 are present exactly once. Their names are T.C.L., Venus Empire, Mars People, Kitsune Clans, Dragon Clans, Reptilian Houses, Gray Collective, Saiyan Empire, Freeza Empire, Giygas Rift Entity, Felegios and Insectoids.

Each expansion faction has one ship record and one ship-build record. The 11 non-Giygas factions also have faction-owned component and technology records. Giygas has a ship/build entry but no faction-owned component or technology entries in this upload.

## Structural checks completed

- All 1,630 JSON records parsed.
- No duplicate IDs were found within the inspected ItemType groups.
- All 210 ship-build records point to a ship ID present in this package.
- No duplicate embedded asset filenames were found.
- The 12 expansion faction IDs do not collide with the 10 faction IDs already in this package.

## Activation status

This audit confirms that the uploaded file is readable as a legacy mod container and that its JSON records are syntactically valid. It does **not** prove that Event Horizon accepts every database reference or that Android activation succeeds.

The user's reported behavior—mod registration and loading followed by a return to default settings—remains unresolved. The next technical gate is checking game-level record compatibility and the settings/initialization records against the target 1.13.2 loader. No in-game success is claimed.
