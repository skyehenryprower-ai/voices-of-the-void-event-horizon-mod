# Container Format Compatibility Research

Research date: 2027-01-01  
Target project: Event Horizon: Space RPG 1.13.2  
Input examined: `Voices_of_the_Void_TCL_Expansion_1.13.2_all_factions_boosted.ehmod`

## Confirmed from the uploaded package audit

The latest uploaded package was previously decoded as a legacy XOR-obfuscated zlib container. Its decompressed record stream yielded 1,856 records, including 1,630 valid JSON records and 226 image assets. See [LATEST_UPLOAD_AUDIT.md](LATEST_UPLOAD_AUDIT.md).

## Confirmed from public compiler/editor source

The current public `juh9870/eh_compiler` source (version 2.0.0) builds an `.ehm` file by:

1. Serializing the mod header and file records.
2. Compressing the serialized payload with zlib.
3. Encrypting the compressed payload using AES-256-GCM.
4. Writing an envelope containing:
   - magic header `0xDADABA5E`;
   - format version `1`;
   - 384-byte RSA-OAEP-wrapped AES key;
   - 12-byte nonce;
   - 16-byte authentication tag;
   - encrypted compressed payload.

The community editor fork's `ModEncryption.cs` uses the same header, version, wrapped-key size, nonce size and authentication-tag size. Its `ModBuilder.cs` also shows the serialized metadata fields: internal serialization version, mod name, GUID, major version and minor version.

References:
- [eh_compiler builder](https://github.com/juh9870/eh_compiler/blob/main/src/builder.rs)
- [eh_compiler encryption](https://github.com/juh9870/eh_compiler/blob/main/src/builder/encrypt.rs)
- [eh_compiler serializer](https://github.com/juh9870/eh_compiler/blob/main/src/se.rs)
- [Community editor ModBuilder](https://github.com/GreyCardinal69/EventHorizon-Editor-Gregory-Black/blob/master/GameDatabase/ModBuilder.cs)
- [Community editor ModEncryption](https://github.com/GreyCardinal69/EventHorizon-Editor-Gregory-Black/blob/master/GameDatabase/ModEncryption.cs)

## Compatibility finding

There is a real container-format difference between the uploaded package's audited legacy XOR/zlib envelope and the AES-GCM envelope emitted by the current public compiler/editor source.

This is a **compatibility risk to investigate**, not a confirmed cause of the user's loading fallback. The public compiler/editor source does not, by itself, prove which envelope the user's exact Android 1.13.2 game build accepts. The user's report that the mod registers and begins loading also means the problem cannot safely be reduced to a simple file-discovery failure.

## What must not be done

- Do not overwrite or discard the uploaded original.
- Do not label a converted package as fixed until its output envelope and internal stream are independently validated.
- Do not claim Android activation without the user's manual test.
- Do not blindly alter ItemType 100/101 startup settings; their intended values and loader semantics need to be checked first.

## Next controlled checks

1. Preserve the exact uploaded bytes and hash as the rollback source.
2. Confirm the mod's internal major/minor version fields and the record-stream terminator convention.
3. Determine whether the exact 1.13.2 loader accepts the legacy envelope, the authenticated envelope, or both.
4. If a conversion is justified, rewrap the same validated compressed payload without changing its JSON records or assets, and verify the output structure.
5. Separately audit ItemType 100 and 101 settings and high-risk cross-record references before changing content.
6. Keep the candidate separate from the original and leave runtime activation to the user's Android test.

## Current status

- Uploaded package decode and JSON syntax: passed in the previous audit.
- Current compiler/editor envelope comparison: researched.
- Exact 1.13.2 loader compatibility: not established.
- Startup-settings semantic audit: pending.
- Converted candidate: not built.
- Android runtime test: pending user test.
