<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `calculateChildType`

**Project:** `com.vrem.wifianalyzer.debug_72.apk`  
**Class:** `com.vrem.wifianalyzer.wifi.accesspoint.AccessPointsAdapterData`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one MessageDigestSpec accepts, after a creation the specification refused

## Confirmed cause

The reported order violation is confirmed because MessageDigest.getInstance("MD5") does not satisfy the rule's constrained Get event; therefore the later update(byte[]) and digest() calls are not preceded by an accepted Get event. The underlying source-level predicate also violates the separate algorithm constraint because MD5 is outside the allow-list.

## Confirmed facts

- calculateChildType creates a java.security.MessageDigest using the literal algorithm name "MD5".
- The MD5 literal does not satisfy the verified MessageDigestSpec algorithm allow-list.
- The source orders the MessageDigest operations as acquisition, update(byte[]), and digest() within one with-receiver scope.
- The observed digest result is used as an in-process runtime discriminator that determines configuration.size through comparisons with fixed TYPE constants.
- The source contains a second analogous MD5-based graph-type discriminator in GraphWrapper.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether calculateChildType is reached in deployed production execution and whether MD5 acquisition succeeds with the deployed provider configuration.
- Whether the exact CrySL rules revision and detector type/value-resolution behavior match the separately verified MessageDigest specification source.
- Whether any contract outside the examined value-flow scope depends on the fixed discriminator values or configuration-size outcome.
- Whether changing the digest derivation would preserve the intended mapping between the package-name-derived value and TYPE1, TYPE2, or TYPE3.

## Predicate assessment

### `The factory call in calculateChildType acquires a java.security.MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The target source imports java.security.MessageDigest and invokes MessageDigest.getInstance("MD5") in calculateChildType.

### `The selected MessageDigest algorithm belongs to the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The target source supplies the literal "MD5", while the verified specification permits only SHA-256, SHA-384, and SHA-512.

### `After the factory acquisition, the target method invokes update(byte[]) and then digest() on the MessageDigest receiver.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Within the with(MessageDigest.getInstance("MD5")) receiver scope, the source calls update(packageName.toByteArray()) before digest(). This is the update-then-digest ordering required by the applicable protocol branch.

### `The digest result is converted to an Int by contentHashCode() before calculateChildType returns it.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The source assigns digest() to a ByteArray and immediately returns digest.contentHashCode() from the runCatching block.

### `A provider implementation for MD5 is available when calculateChildType executes in the deployed environment.` — unknown (the evidence does not decide)

Evidence IDs: . getInstance("MD5") can depend on the deployed provider configuration, and the supplied material does not provide a deployed-runtime reproduction or provider inventory.

### `The calculateChildType path executes in production with the observed package-name input.` — unknown (the evidence does not decide)

Evidence IDs: . The source establishes a call from update to calculateChildType, but supplied evidence does not establish production execution or runtime state.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The selected MessageDigest algorithm belongs to the specification allow-list {SHA-256, SHA-384, SHA-512}.**
  The target source supplies the literal "MD5", while the verified specification permits only SHA-256, SHA-384, and SHA-512.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the MD5 factory algorithm with SHA-256 and regenerate the internal fixed discriminator values used by the TYPE comparisons so each supported package-name input retains its existing configuration-size classification. Update deterministic unit tests for those package-name-to-size mappings. Treat the analogous GraphWrapper MD5 discriminator as a separately identified internal migration candidate rather than relying on this target-only change to remediate it.

- calculateChildType creates a java.security.MessageDigest using the literal algorithm name "MD5".
- The MD5 literal does not satisfy the verified MessageDigestSpec algorithm allow-list.
- The source orders the MessageDigest operations as acquisition, update(byte[]), and digest() within one with-receiver scope.
- The observed digest result is used as an in-process runtime discriminator that determines configuration.size through comparisons with fixed TYPE constants.
- The source contains a second analogous MD5-based graph-type discriminator in GraphWrapper.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Replace the MD5 factory algorithm with SHA-256 and regenerate the internal fixed discriminator values used by the TYPE comparisons so each supported package-name input retains its existing configuration-size classification. Update deterministic unit tests for those package-name-to-size mappings. Treat the analogous GraphWrapper MD5 discriminator as a separately identified internal migration candidate rather than relying on this target-only change to remediate it.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest computes message digests; `digest(byte[])` performs a final update and completion; digesting resets the object; reset explicitly discards accumulated input.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Algorithm suitability is application-dependent, and separate digest instances are the documented alternative when cloning is unavailable and intermediate digests are known in advance.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit output lengths; Java SE 25 mandates SHA-1, SHA-256, and SHA-384 but not SHA-512 in its MessageDigest mandatory-support table.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android API reference lists SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule specifies `java.security.MessageDigest`, enumerates the matching getInstance/update/digest event forms, requires `Get, (DWOU | (Update+, Digest))+`, and applies algorithm and buffer-range constraints.
