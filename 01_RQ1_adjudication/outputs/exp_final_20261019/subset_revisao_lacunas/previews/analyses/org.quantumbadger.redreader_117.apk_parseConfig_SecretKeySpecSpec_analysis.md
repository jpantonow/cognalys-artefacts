<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `parseConfig`

**Project:** `org.quantumbadger.redreader_117.apk`  
**Class:** `org.quantumbadger.redreader.common.General`  
**Specification:** `SecretKeySpecSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the keyMaterial given to SecretKeySpec(byte[], String) was not observed to have been prepared by a Key.getEncoded()

## Confirmed cause

The dynamic analysis observed this violation while the app ran: the keyMaterial given to SecretKeySpec(byte[], String) was not observed to have been prepared by a Key.getEncoded()

## Confirmed facts

- `parseConfig` constructs a `javax.crypto.spec.SecretKeySpec` from `b1` and the literal algorithm string `"AES"`.
- The governed construction matches the specification's c1 two-argument event shape, and `AES` is an allowed specification algorithm value.
- The `b1` argument is sourced from an `appIds(context)` digest output at the supplied direct caller.
- The supplied source does not establish the length of `b1` at the governed call.
- The runtime measurement observed a single byte-material fingerprint at the governed call across 99 reporting runs on the measured emulator campaign.
- The supplied specification does not define what source facts establish `preparedKeyMaterial` or `randomized`, nor does it define how `offset` and `len` are evaluated for c1.
- The source uses the constructed key and a newly allocated `ByteArray(16)` IV to initialize an AES/CBC/PKCS5PADDING cipher in decrypt mode.

## Unsupported hypotheses

None reported.

## Missing evidence

- What exact source or runtime facts the detector recognizes as `preparedKeyMaterial[b1]` or `randomized[b1]`.
- Whether the `appIds(context)` SHA-256 digest output satisfies either required provenance predicate under the governing detector implementation.
- How the specification assigns or interprets `offset` and `len` for its two-argument c1 event.
- What the actual `b1` array length is at the governed constructor in relevant executions.
- Whether other executions can provide different key-material values than the single value fingerprinted in the measured 99-run campaign.

## Predicate assessment

### `The `parseConfig` call site constructs a `javax.crypto.spec.SecretKeySpec` using the two-argument constructor shape with `b1` as key material and `"AES"` as the algorithm.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports `javax.crypto.spec.SecretKeySpec` and invokes `SecretKeySpec(b1, "AES")`. This matches the specification's c1 two-argument event shape.

### `The `parseConfig` method contains exactly one governed `SecretKeySpec` construction event.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The supplied complete target method contains one `SecretKeySpec(b1, "AES")` expression and no other `SecretKeySpec` construction expression. The specification's protocol permits one c1 or c2 construction event.

### `The key-algorithm argument at the governed construction is one of the four algorithm strings allowed by the specification.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source passes the literal `"AES"`, and `AES` is explicitly in the specification's allowed set.

### `The key-material argument at the governed construction is not a `java.lang.String`.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. `parseConfig` declares `b1` as `ByteArray`, and passes that parameter directly to the governed constructor. The specification requires `neverTypeOf[keyMaterial, java.lang.String]`.

### `The key-material length satisfies the specification's `length[keyMaterial] >= offset + len` constraint for the two-argument constructor event.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes that `b1` is a `ByteArray`, but does not establish its length. In addition, the specification declares `offset` and `len` without binding them in c1 and does not define how this constraint is evaluated for c1.

### `The key material supplied as `b1` satisfies the specification's detector-recognized `preparedKeyMaterial[b1] || randomized[b1]` predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source shows a deterministic-looking dataflow from `appIds(context)` into `b1`, and the runtime measurement observed one fingerprint at the call site across 99 runs. However, the specification does not define the producers, propagation, or evidence threshold for either `preparedKeyMaterial` or `randomized`; the supplied evidence therefore does not decide whether either detector predicate holds.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not change the key bytes, derivation, or cipher input until the detector's required-provenance semantics are established and the encrypted-configuration compatibility contract is known. A randomized replacement is not forward compatible unless it preserves decryption of the configuration bytes processed by this method.

- `parseConfig` constructs a `javax.crypto.spec.SecretKeySpec` from `b1` and the literal algorithm string `"AES"`.
- The governed construction matches the specification's c1 two-argument event shape, and `AES` is an allowed specification algorithm value.
- The `b1` argument is sourced from an `appIds(context)` digest output at the supplied direct caller.
- The runtime measurement observed a single byte-material fingerprint at the governed call across 99 reporting runs on the measured emulator campaign.
- The supplied specification does not define what source facts establish `preparedKeyMaterial` or `randomized`, nor does it define how `offset` and `len` are evaluated for c1.
- The source uses the constructed key and a newly allocated `ByteArray(16)` IV to initialize an AES/CBC/PKCS5PADDING cipher in decrypt mode.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-006, CLM-007

**Strategy:** Do not change the key bytes, derivation, or cipher input until the detector's required-provenance semantics are established and the encrypted-configuration compatibility contract is known. A randomized replacement is not forward compatible unless it preserves decryption of the configuration bytes processed by this method.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — `SecretKeySpec` represents raw byte-array secret keys without key parameters; it does not validate algorithm-specific key validity, and directs use of an algorithm-specific key-specification class such as `DESKeySpec` when those checks are required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — `getEncoded()` returns a key's primary encoding or `null` if encoding is unsupported; generic key encodings can use external standard formats.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — `SecretKeyFactory` converts between opaque `SecretKey` objects and transparent key specifications, subject to provider support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `RAW` denotes raw key bytes.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — The current serialized-form reference lists `SecretKeySpec` serial UID `6577238317307289933L` and fields `algorithm` and `key`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — The rule is declared for `javax.crypto.spec.SecretKeySpec`, lists the two displayed `SecretKeySpec` constructor event shapes, and requires its stated constraints and provenance-or-randomization predicate.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/spec/SecretKeySpec.html) — SecretKeySpec is a Java cryptography API class whose constructor accepts a byte array containing key material and an algorithm name.
