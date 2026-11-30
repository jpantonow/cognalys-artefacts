<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `fetch`

**Project:** `com.gelakinetic.mtgfam_99.apk`  
**Class:** `com.gelakinetic.mtgfam.helpers.tcgp.MarketPriceFetcher$1`  
**Specification:** `SecretKeySpecSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the keyMaterial given to SecretKeySpec(byte[], String) was not observed to have been prepared by a Key.getEncoded()

## Confirmed cause

The governed two-argument `javax.crypto.spec.SecretKeySpec` call receives AES key bytes derived from the application-compiled `R.string.key_lastLegalityUpdate` resource through substring and UTF-8 encoding. Those bytes are constant across observed runs and are neither prepared key material nor randomized material, violating the rule's required `preparedKeyMaterial[keyMaterial] || randomized[keyMaterial]` predicate.

## Confirmed facts

- The target method constructs a javax.crypto.spec.SecretKeySpec using the two-argument form with UTF-8 bytes as key material and "AES" as the algorithm.
- The material supplied to the SecretKeySpec constructor is derived from R.string.key_lastLegalityUpdate, which is compiled into the application.
- The specification requires allowed algorithm text, its stated length and type constraints, and preparedKeyMaterial[keyMaterial] or randomized[keyMaterial] for its governed constructor events.
- The runtime measurement observed one byte-material fingerprint across three reporting runs at the governed call location.
- The constructed SecretKey is used to derive the IvParameterSpec and both are used for the displayed decrypt calls whose outputs are passed to api.getAccessToken.

## Unsupported hypotheses

None reported.

## Missing evidence

- How the rule evaluates length[keyMaterial] >= offset + len for the two-argument c1 event.
- Which detector-recognized sources or transformations establish preparedKeyMaterial or randomized.
- Whether the diagnostic's Key.getEncoded() wording maps to preparedKeyMaterial, randomized, another detector predicate, or only a monitor-specific observation.
- Whether any downstream cryptographic provider or protocol imposes additional key-length, key-format, or interoperability requirements; the supplied evidence does not establish such a contract.

## Predicate assessment

### `The reviewed invocation is a permitted two-argument javax.crypto.spec.SecretKeySpec construction event.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports javax.crypto.spec.SecretKeySpec and constructs it with a byte-array expression and the algorithm argument "AES", matching the specification's c1 event shape.

### `The keyAlgorithm argument is one of the algorithm values permitted by the specification.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor's second argument is the literal "AES", which is included in the specification's listed algorithm values.

### `The keyMaterial argument is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source passes the result of getBytes(StandardCharsets.UTF_8) to the constructor. The specification requires keyMaterial not to have type java.lang.String.

### `The keyMaterial length satisfies the specification's length[keyMaterial] >= offset + len condition.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001. The specification applies this condition to c1, but c1 does not bind offset or len and the supplied specification does not define how the condition is evaluated for the two-argument constructor.

### `The keyMaterial is prepared key material or randomized material as required by the specification.` — violated (the requirement does not hold)

Evidence IDs: CONST-001, SRC-001, SPEC-001. The key-material bytes are built from R.string.key_lastLegalityUpdate, a resource compiled into the application, followed by substring and UTF-8 encoding. The constant-material analysis establishes that these transformations retain constant material. Compiled-in material is neither randomized nor prepared key material for this requirement.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The keyMaterial is prepared key material or randomized material as required by the specification.**
  The key-material bytes are built from R.string.key_lastLegalityUpdate, a resource compiled into the application, followed by substring and UTF-8 encoding. The constant-material analysis establishes that these transformations retain constant material. Compiled-in material is neither randomized nor prepared key material for this requirement.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the application-compiled AES key material with an approved key-management or provisioning mechanism that supplies prepared or generated key bytes, and stop deriving the CBC IV from the key. Preserve decryption of ciphertext produced under the current scheme during an explicitly reviewed migration period; coordinate the ciphertext producer and any IV/key-identifier representation rather than silently changing the client-side key alone.

- The target method constructs a javax.crypto.spec.SecretKeySpec using the two-argument form with UTF-8 bytes as key material and "AES" as the algorithm.
- The material supplied to the SecretKeySpec constructor is derived from R.string.key_lastLegalityUpdate, which is compiled into the application.
- The specification requires allowed algorithm text, its stated length and type constraints, and preparedKeyMaterial[keyMaterial] or randomized[keyMaterial] for its governed constructor events.
- The runtime measurement observed one byte-material fingerprint across three reporting runs at the governed call location.
- The constructed SecretKey is used to derive the IvParameterSpec and both are used for the displayed decrypt calls whose outputs are passed to api.getAccessToken.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Replace the application-compiled AES key material with an approved key-management or provisioning mechanism that supplies prepared or generated key bytes, and stop deriving the CBC IV from the key. Preserve decryption of ciphertext produced under the current scheme during an explicitly reviewed migration period; coordinate the ciphertext producer and any IV/key-identifier representation rather than silently changing the client-side key alone.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — `SecretKeySpec` represents raw byte-array secret keys without key parameters; it does not validate algorithm-specific key validity, and directs use of an algorithm-specific key-specification class such as `DESKeySpec` when those checks are required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — `getEncoded()` returns a key's primary encoding or `null` if encoding is unsupported; generic key encodings can use external standard formats.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — `SecretKeyFactory` converts between opaque `SecretKey` objects and transparent key specifications, subject to provider support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `RAW` denotes raw key bytes.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — The current serialized-form reference lists `SecretKeySpec` serial UID `6577238317307289933L` and fields `algorithm` and `key`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — The rule is declared for `javax.crypto.spec.SecretKeySpec`, lists the two displayed `SecretKeySpec` constructor event shapes, and requires its stated constraints and provenance-or-randomization predicate.
