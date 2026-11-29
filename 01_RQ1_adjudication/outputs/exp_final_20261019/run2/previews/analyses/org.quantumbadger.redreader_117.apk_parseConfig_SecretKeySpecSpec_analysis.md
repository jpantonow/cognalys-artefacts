<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `parseConfig`

**Project:** `org.quantumbadger.redreader_117.apk`  
**Class:** `org.quantumbadger.redreader.common.General`  
**Specification:** `SecretKeySpecSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `unknown`
- **Runtime security impact:** `unknown`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the keyMaterial given to SecretKeySpec(byte[], String) was not observed to have been prepared by a Key.getEncoded()

## Confirmed cause

No source-level cause for the reported UnsatisfiedConstraint is confirmed. The source establishes that b1 reaches the governed AES SecretKeySpec constructor through appIds(context), but the rule-required preparedKeyMaterial-or-randomized predicate, and the diagnostic's asserted Key.getEncoded() relation to it, are undefined in the supplied rule material.

## Confirmed facts

- parseConfig constructs javax.crypto.spec.SecretKeySpec from b1 with the literal algorithm "AES".
- The supplied SecretKeySpec rule requires an allowed algorithm value, the declared length and non-String constraints, and preparedKeyMaterial or randomized material for either permitted constructor event.
- initAppConfig is a resolved repository caller of parseConfig and supplies b1 from appIds(context) and b2 from a configuration buffer.
- Within the observed 99 runtime reporting runs, the key-material byte array reaching the reported source location had one distinct fingerprint.
- The runtime fingerprint observation does not establish which source expression produced b1 or whether b1 satisfies the rule's preparedKeyMaterial or randomized predicate.
- The supplied rule source does not define the semantics, producers, or propagation requirements of preparedKeyMaterial or randomized, and does not define evaluation of offset and len for c1.

## Unsupported hypotheses

None reported.

## Missing evidence

- What source produces AndroidCommon.getPackageInfo(context).ids, and whether those values are stored, imported, generated, or otherwise prepared key material.
- What exact evidence the governing detector accepts for preparedKeyMaterial and randomized, including its treatment of hashes and Kotlin-compiled code.
- Whether the detector diagnostic's Key.getEncoded() wording is equivalent to the CrySL preparedKeyMaterial predicate.
- How the rule evaluates length[keyMaterial] >= offset + len for the c1 two-argument constructor event, where offset and len are unbound.
- Whether values outside the observed runtime campaign can reach the constructor with different b1 material or provenance.
- Whether the derived b1 bytes are suitable key material for the intended AES decryption operation; the supplied SecretKeySpec API and rule evidence do not establish algorithm-specific key validity or downstream compatibility.

## Predicate assessment

### `The governed SecretKeySpec construction protocol contains exactly one permitted constructor event in parseConfig.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. parseConfig contains one two-argument SecretKeySpec construction. The imported type is javax.crypto.spec.SecretKeySpec, and the rule permits its two-argument c1 event as one alternative of the required protocol.

### `The SecretKeySpec keyAlgorithm argument is one of the rule's permitted values.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The construction passes the literal algorithm string "AES", which is explicitly included in the rule's allow-list.

### `The SecretKeySpec keyMaterial argument is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. parseConfig declares b1 as ByteArray and passes b1 as the keyMaterial argument.

### `The SecretKeySpec keyMaterial length satisfies the rule's length condition.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, SRC-001. The rule applies length[keyMaterial] >= offset + len to c1, but c1 does not bind offset or len and the supplied specification does not define how those variables are evaluated for the two-argument event. Therefore the condition cannot be decided for this call.

### `The SecretKeySpec keyMaterial is detector-recognized as prepared key material or randomized material.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALL-001, RUN-001, SPEC-001. The source shows b1 is supplied by initAppConfig from appIds(context), and appIds hashes package-info ids with the package name. However, the supplied rule does not define preparedKeyMaterial or randomized, the supplied evidence does not define detector-recognized propagation for this derivation, and the producer of the package-info ids is outside the supplied source. The runtime measurement shows one key-material fingerprint over 99 observed runs, but does not establish source provenance or refute either rule predicate.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter the b1 derivation or replace SecretKeySpec solely to satisfy the diagnostic. First establish the governing engine's provenance-predicate semantics and the compatibility contract for configuration records encrypted with the current derived key; any later change must preserve decryption of applicable existing records or include an established compatible reader/migration path.

- parseConfig constructs javax.crypto.spec.SecretKeySpec from b1 with the literal algorithm "AES".
- The supplied SecretKeySpec rule requires an allowed algorithm value, the declared length and non-String constraints, and preparedKeyMaterial or randomized material for either permitted constructor event.
- initAppConfig is a resolved repository caller of parseConfig and supplies b1 from appIds(context) and b2 from a configuration buffer.
- Within the observed 99 runtime reporting runs, the key-material byte array reaching the reported source location had one distinct fingerprint.
- The runtime fingerprint observation does not establish which source expression produced b1 or whether b1 satisfies the rule's preparedKeyMaterial or randomized predicate.
- The supplied rule source does not define the semantics, producers, or propagation requirements of preparedKeyMaterial or randomized, and does not define evaluation of offset and len for c1.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Do not alter the b1 derivation or replace SecretKeySpec solely to satisfy the diagnostic. First establish the governing engine's provenance-predicate semantics and the compatibility contract for configuration records encrypted with the current derived key; any later change must preserve decryption of applicable existing records or include an established compatible reader/migration path.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — `SecretKeySpec` represents raw byte-array secret keys without key parameters; it does not validate algorithm-specific key validity, and directs use of an algorithm-specific key-specification class such as `DESKeySpec` when those checks are required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — `getEncoded()` returns a key's primary encoding or `null` if encoding is unsupported; generic key encodings can use external standard formats.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — `SecretKeyFactory` converts between opaque `SecretKey` objects and transparent key specifications, subject to provider support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `RAW` denotes raw key bytes.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — The current serialized-form reference lists `SecretKeySpec` serial UID `6577238317307289933L` and fields `algorithm` and `key`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — The rule is declared for `javax.crypto.spec.SecretKeySpec`, lists the two displayed `SecretKeySpec` constructor event shapes, and requires its stated constraints and provenance-or-randomization predicate.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/spec/SecretKeySpec.html) — SecretKeySpec is a Java cryptography API class whose constructor accepts a byte array containing key material and an algorithm name.
