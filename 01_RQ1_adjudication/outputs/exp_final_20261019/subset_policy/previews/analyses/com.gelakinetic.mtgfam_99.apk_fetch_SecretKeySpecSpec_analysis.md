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
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the keyMaterial given to SecretKeySpec(byte[], String) was not observed to have been prepared by a Key.getEncoded()

## Confirmed cause

MarketPriceFetcher.fetch converts the application-compiled R.string.key_lastLegalityUpdate value to bytes and passes those constant bytes directly as keyMaterial to the governed two-argument SecretKeySpec constructor. This material is neither generated/randomized nor prepared key material, violating the rule's required preparedKeyMaterial[keyMaterial] || randomized[keyMaterial] predicate.

## Confirmed facts

- The reviewed fetch method constructs a SecretKeySpec with byte material derived from context.getString(R.string.key_lastLegalityUpdate) and with algorithm argument "AES".
- The byte material passed to SecretKeySpec is derived from a resource value compiled into the application.
- The reviewed code obtains an IV argument by calling getEncoded() on the constructed SecretKeySpec.
- The same constructed SecretKeySpec and IV are used to decrypt three strings before those decrypted values are supplied to TcgpApi.getAccessToken.
- The runtime measurement observed a single fingerprint for the governed call's byte[] material across three reporting runs.
- The supplied SecretKeySpec specification requires an allow-listed algorithm, a non-String keyMaterial value, a length constraint, and prepared-or-randomized key material for its c1 event.
- The specification does not define preparedKeyMaterial, randomized, or the evaluation of offset and len for the two-argument c1 event.

## Unsupported hypotheses

None reported.

## Missing evidence

- How the specification evaluates length[keyMaterial] >= offset + len for the two-argument c1 event, where offset and len are unbound.
- What exact detector facts define preparedKeyMaterial and randomized, including whether a Key.getEncoded() observation maps to preparedKeyMaterial.
- What the compiled resource string's runtime length is after substring(0, 16) and UTF-8 encoding; this does not resolve the c1 length predicate without the specification's missing offset-and-len semantics.

## Predicate assessment

### `The governed SecretKeySpec construction uses exactly one permitted constructor event in the reviewed fetch method.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source imports javax.crypto.spec.SecretKeySpec and contains one two-argument construction, matching the specification's c1 event shape. The specification orders exactly one alternative constructor event, c1 or c2.

### `The SecretKeySpec keyAlgorithm argument is one of the specification's permitted values.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The reviewed two-argument construction supplies the literal "AES", which is included in the specification's stated allow-list.

### `The SecretKeySpec keyMaterial argument is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source supplies the result of getBytes(StandardCharsets.UTF_8) to the constructor's keyMaterial position, and the governed c1 constructor event takes byte[] key material rather than a String.

### `The SecretKeySpec keyMaterial satisfies the specification's length constraint.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification applies length[keyMaterial] >= offset + len to c1, but c1 binds neither offset nor len and the supplied specification does not define how those values are evaluated for the two-argument constructor. The source expression's resulting byte-array length also cannot be determined without the compiled resource value.

### `The SecretKeySpec keyMaterial is prepared key material or randomized material.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CONST-001, SPEC-001. The constructor argument is built from R.string.key_lastLegalityUpdate, a value compiled into the application. The recorded static flow establishes that substring and getBytes preserve that constant material. Compiled-in bytes are neither randomized nor prepared key material for this requirement.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The SecretKeySpec keyMaterial is prepared key material or randomized material.**
  The constructor argument is built from R.string.key_lastLegalityUpdate, a value compiled into the application. The recorded static flow establishes that substring and getBytes preserve that constant material. Compiled-in bytes are neither randomized nor prepared key material for this requirement.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the application-compiled byte material used for the initial SecretKeySpec with key material from a managed generated or imported SecretKey lifecycle, and do not derive the IV from that key's encoding. Before removing the legacy material, re-encrypt or otherwise replace every value that the current key/IV decrypts so the three plaintext arguments supplied to TcgpApi.getAccessToken remain unchanged under the new scheme. The rollout must preserve the existing ciphertext/key-format and access-token-input contract or explicitly rotate it with its owner.

- The reviewed fetch method constructs a SecretKeySpec with byte material derived from context.getString(R.string.key_lastLegalityUpdate) and with algorithm argument "AES".
- The byte material passed to SecretKeySpec is derived from a resource value compiled into the application.
- The reviewed code obtains an IV argument by calling getEncoded() on the constructed SecretKeySpec.
- The same constructed SecretKeySpec and IV are used to decrypt three strings before those decrypted values are supplied to TcgpApi.getAccessToken.
- The supplied SecretKeySpec specification requires an allow-listed algorithm, a non-String keyMaterial value, a length constraint, and prepared-or-randomized key material for its c1 event.
- The specification does not define preparedKeyMaterial, randomized, or the evaluation of offset and len for the two-argument c1 event.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-006, CLM-007

**Strategy:** Replace the application-compiled byte material used for the initial SecretKeySpec with key material from a managed generated or imported SecretKey lifecycle, and do not derive the IV from that key's encoding. Before removing the legacy material, re-encrypt or otherwise replace every value that the current key/IV decrypts so the three plaintext arguments supplied to TcgpApi.getAccessToken remain unchanged under the new scheme. The rollout must preserve the existing ciphertext/key-format and access-token-input contract or explicitly rotate it with its owner.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — `SecretKeySpec` represents raw byte-array secret keys without key parameters; it does not validate algorithm-specific key validity, and directs use of an algorithm-specific key-specification class such as `DESKeySpec` when those checks are required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — `getEncoded()` returns a key's primary encoding or `null` if encoding is unsupported; generic key encodings can use external standard formats.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — `SecretKeyFactory` converts between opaque `SecretKey` objects and transparent key specifications, subject to provider support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `RAW` denotes raw key bytes.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — The current serialized-form reference lists `SecretKeySpec` serial UID `6577238317307289933L` and fields `algorithm` and `key`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — The rule is declared for `javax.crypto.spec.SecretKeySpec`, lists the two displayed `SecretKeySpec` constructor event shapes, and requires its stated constraints and provenance-or-randomization predicate.
