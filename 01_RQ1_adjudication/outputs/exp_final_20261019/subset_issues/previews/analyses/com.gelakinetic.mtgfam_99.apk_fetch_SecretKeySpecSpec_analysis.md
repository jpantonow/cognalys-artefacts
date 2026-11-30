<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `fetch`

**Project:** `com.gelakinetic.mtgfam_99.apk`  
**Class:** `com.gelakinetic.mtgfam.helpers.tcgp.MarketPriceFetcher$1`  
**Specification:** `SecretKeySpecSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the keyMaterial given to SecretKeySpec(byte[], String) was not observed to have been prepared by a Key.getEncoded()

## Confirmed cause

The governed javax.crypto.spec.SecretKeySpec(byte[], String) call receives AES key bytes derived from a compiled application resource via substring(...).getBytes(...). That constant-derived material is neither prepared key material nor randomized material, violating the rule's required preparedKeyMaterial[keyMaterial] || randomized[keyMaterial] predicate (CLM-001, CLM-002, CLM-003; SRC-001, CONST-001, SPEC-001).

## Confirmed facts

- fetch constructs an imported javax.crypto.spec.SecretKeySpec with byte material derived from context.getString(R.string.key_lastLegalityUpdate).substring(0, 16).getBytes(StandardCharsets.UTF_8) and the algorithm literal "AES".
- The SecretKeySpec specification governs the two-argument SecretKeySpec(keyMaterial, keyAlgorithm) event and requires an allowed algorithm, the listed material constraints, and preparedKeyMaterial[keyMaterial] or randomized[keyMaterial].
- The reviewed key material is derived from a resource value compiled into the application, and the same constant source reaches the IV construction through sk.getEncoded().
- In three measured application runs, the byte material reaching the governed call had one distinct fingerprint across the runs.
- The SecretKeySpec created in fetch is used with an IvParameterSpec derived from its encoding in three decrypt calls whose results are passed to TcgpApi.getAccessToken.

## Unsupported hypotheses

None reported.

## Missing evidence

- How the specification evaluates its offset-and-len length constraint for the c1 two-argument constructor event.
- What analysis facts establish preparedKeyMaterial or randomized, and whether the detector's Key.getEncoded() wording maps to either rule predicate.
- Whether the runtime measurement's observed byte array can be attributed to a particular source expression; the measurement does not establish its source expression.

## Predicate assessment

### `The method's governed SecretKeySpec construction sequence contains exactly one permitted constructor event.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The imported javax.crypto.spec.SecretKeySpec is constructed once in fetch using the two-argument shape SecretKeySpec(byte[], String), which is the specification's c1 event.

### `The keyAlgorithm argument to the governed SecretKeySpec construction is one of the specification's allowed values.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor's second argument is the literal "AES", and the specification allow-list includes "AES".

### `The keyMaterial argument to the governed SecretKeySpec construction is byte-array material rather than a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The argument is produced by getBytes(StandardCharsets.UTF_8) and is passed to the byte-array constructor form named by the specification.

### `The keyMaterial length satisfies the specification's required length relation.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001. The specification applies length[keyMaterial] >= offset + len to c1, but c1 does not bind offset or len and the supplied specification does not define how that relation is evaluated for the two-argument constructor.

### `The keyMaterial supplied to the governed SecretKeySpec construction is prepared key material or randomized material.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CONST-001, SPEC-001. The byte material is built from R.string.key_lastLegalityUpdate, a value compiled into the application, through substring and getBytes. Compiled-in material is neither randomized nor prepared key material for this requirement.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The keyMaterial supplied to the governed SecretKeySpec construction is prepared key material or randomized material.**
  The byte material is built from R.string.key_lastLegalityUpdate, a value compiled into the application, through substring and getBytes. Compiled-in material is neither randomized nor prepared key material for this requirement.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not replace the current material with another embedded static key or a cosmetic Key.getEncoded() conversion. A secure remediation requires moving the access-token secret/provisioning boundary out of the packaged resource, or adopting platform-generated non-exportable key material together with a coordinated migration of the encrypted values and their producer/consumer protocol.

- fetch constructs an imported javax.crypto.spec.SecretKeySpec with byte material derived from context.getString(R.string.key_lastLegalityUpdate).substring(0, 16).getBytes(StandardCharsets.UTF_8) and the algorithm literal "AES".
- The SecretKeySpec specification governs the two-argument SecretKeySpec(keyMaterial, keyAlgorithm) event and requires an allowed algorithm, the listed material constraints, and preparedKeyMaterial[keyMaterial] or randomized[keyMaterial].
- The reviewed key material is derived from a resource value compiled into the application, and the same constant source reaches the IV construction through sk.getEncoded().
- The SecretKeySpec created in fetch is used with an IvParameterSpec derived from its encoding in three decrypt calls whose results are passed to TcgpApi.getAccessToken.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005

**Strategy:** Do not replace the current material with another embedded static key or a cosmetic Key.getEncoded() conversion. A secure remediation requires moving the access-token secret/provisioning boundary out of the packaged resource, or adopting platform-generated non-exportable key material together with a coordinated migration of the encrypted values and their producer/consumer protocol.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — `SecretKeySpec` represents raw byte-array secret keys without key parameters; it does not validate algorithm-specific key validity, and directs use of an algorithm-specific key-specification class such as `DESKeySpec` when those checks are required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — `getEncoded()` returns a key's primary encoding or `null` if encoding is unsupported; generic key encodings can use external standard formats.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — `SecretKeyFactory` converts between opaque `SecretKey` objects and transparent key specifications, subject to provider support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `RAW` denotes raw key bytes.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — The current serialized-form reference lists `SecretKeySpec` serial UID `6577238317307289933L` and fields `algorithm` and `key`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — The rule is declared for `javax.crypto.spec.SecretKeySpec`, lists the two displayed `SecretKeySpec` constructor event shapes, and requires its stated constraints and provenance-or-randomization predicate.
