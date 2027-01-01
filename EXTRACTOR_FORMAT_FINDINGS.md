# Extractor Format Findings — Event Horizon Mod Recovery

Date: 2027-01-01  
Target under investigation: Event Horizon: Space RPG 1.13.2 Android  
Source examined: Event Horizon Mod Extractor public implementation

## New finding

The community extractor source explicitly distinguishes three input cases:

1. **V8+ envelope:** little-endian magic `0xDADABA5E`; format version integer at byte offset 4 must equal 1. The extractor reads a 384-byte wrapped key, 12-byte nonce, 16-byte authentication tag and encrypted body, decrypts the wrapped key using RSA-OAEP/SHA-256, decrypts the body using AES-GCM, then inflates the decrypted zlib payload.
2. **Legacy envelope with header:** little-endian magic `0xDA7ABA5E`; the four-byte magic is skipped before the legacy XOR stream is decoded. The decoded stream is zlib-inflated. The metadata parser then reads an internal serialization version, mod name, GUID, and two version integers.
3. **Legacy envelope without header:** no recognized magic; the XOR stream starts at byte zero and is zlib-inflated. The metadata parser reads mod name and GUID directly, without the version/header fields used by the headered legacy case.

The legacy XOR stream in this extractor uses a payload-size-seeded pair of 32-bit states. Its decoded byte stream is then passed to zlib inflate. This is independent evidence for the legacy container family and shows why simply labelling all legacy archives invalid would be incorrect.

## Record stream evidence

The extractor parses a byte-oriented record stream after the metadata:
- record type 0 terminates the stream;
- type 1 contains a JSON/text record with a 32-bit length prefix;
- types 2 through 5 contain a path/name followed by a 32-bit length-prefixed byte payload;
- unknown record types cause the extractor to stop with an error.

For V8+, the parser uses safe length-prefixed readers; for legacy formats it uses the older fixed-length readers. This difference is important when comparing serializer generations.

## What this does and does not prove

**Proves:** the public extractor intentionally supports both V8+ and two legacy container variants, and documents their header detection, legacy transform, compression and top-level record framing.

**Does not prove:** which variants are accepted by the exact Android 1.13.2 game loader; whether the user's latest file has the legacy header or no-header variant; whether the latest file's internal serialization version and terminator are valid; or whether any package-level references/settings cause the reported fallback.

The extractor is an independent parser, not the target game's runtime. Its support for a format is not equivalent to the game's acceptance of that format.

## Recovery consequence

Before attempting conversion, inspect the first four bytes of the exact uploaded package and classify it as:
- `0xDADABA5E` (V8+ candidate);
- `0xDA7ABA5E` (headered legacy);
- neither (no-header legacy or unsupported/corrupt input).

Then decode using the matching branch and verify the full record stream ends cleanly at type 0. Do not guess the format based only on a filename, file size, or another package.

## Source

- Extractor repository and README: https://github.com/TheSodaSoda/Event-Horizon-Mod-Extractor
- Extractor implementation: https://github.com/TheSodaSoda/Event-Horizon-Mod-Extractor/blob/main/index.html
- Online extractor description: https://thesodasoda.github.io/Event-Horizon-Mod-Extractor/

This is source-code research only. No user package was decoded, rebuilt or game-tested during this update.
