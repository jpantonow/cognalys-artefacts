<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `calculateChildType`

**Project:** `com.vrem.wifianalyzer.debug_72.apk`  
**Class:** `com.vrem.wifianalyzer.wifi.accesspoint.AccessPointsAdapterData`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one MessageDigestSpec accepts, after a creation the specification refused

## Confirmed cause

No source-level cause for the reported order violation is established: the reviewed receiver performs update(byte[]) before digest(), satisfying the verified update-then-digest branch (CLM-005). Separately, getInstance("MD5") violates the factory-algorithm constraint (CLM-004), which is not the reported order requirement.

## Confirmed facts

- calculateChildType imports java.security.MessageDigest and obtains an instance using the literal algorithm name "MD5".
- calculateChildType invokes update(packageName.toByteArray()) and then digest() on the acquired MessageDigest within the same Kotlin with scope.
- The verified MessageDigestSpec permits the update-then-digest() branch after acquisition, but permits only SHA-256, SHA-384, and SHA-512 as factory algorithms.
- The source's MD5 factory argument fails the verified MessageDigestSpec algorithm-membership requirement.
- The source's explicit update(byte[]) followed by digest() call order matches the update-then-digest branch of the verified MessageDigestSpec protocol.
- The digest result is reduced with contentHashCode() and used to select the configuration size through TYPE1, TYPE2, and TYPE3 comparisons.

## Unsupported hypotheses

None reported.

## Missing evidence

- Why the reporting detector issued an order diagnostic when the supplied source establishes an update(byte[]) followed by digest() sequence.
- Whether the detector's bundled CrySL rule revision and call-resolution behavior match the supplied verified master-branch specification.
- Whether MD5 is available and the protected digest sequence completes under each deployed Android provider and build variant.
- Which contentHashCode() values arise for deployed package names and which TYPE-based configuration-size branch is selected.
- Whether the digest-derived discriminator or its resulting configuration behavior is constrained by data outside the supplied repository scope.
- Whether the use has a security-sensitive purpose beyond the directly established runtime size-discriminator flow.

## Predicate assessment

### `The digest factory algorithm belongs to the MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed source calls the imported java.security.MessageDigest.getInstance with the literal "MD5". MD5 is not one of the three algorithms permitted by the verified specification.

### `The receiver-specific MessageDigest operation order follows an acquisition, one or more updates, and a no-argument digest completion.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Within the Kotlin with block on the object returned by MessageDigest.getInstance, the source invokes update(byte[]) before digest(). This is the update-then-digest branch permitted by the verified protocol.

### `The MessageDigest usage fully conforms to the verified MessageDigestSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Although the source order is acquisition followed by update(byte[]) and digest(), full conformance also requires the factory algorithm to be in the specification allow-list. The literal MD5 fails that constraint.

### `The update invocation is a modeled MessageDigest update(byte[]) operation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call is inside the with scope whose receiver is the MessageDigest returned by getInstance, and its sole argument is packageName.toByteArray(). The specification models update(byte[]).

### `The digest completion is a modeled MessageDigest digest() operation following the update.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The no-argument digest() call occurs after update(byte[]) in the same with scope. The specification permits digest() after one or more modeled updates.

### `The digest computation completes successfully on the deployed Android runtime.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The source catches failures through runCatching and substitutes TYPE1, but it does not establish provider availability, successful factory acquisition, or successful completion at runtime.

### `The digest output serves a security-sensitive purpose such as authentication or adversarial integrity verification.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003. The established local flow applies contentHashCode() to the digest and uses the resulting integer to select a configuration size. No supplied evidence establishes authentication, integrity verification, or another security-sensitive consumption.

### `Changing the digest algorithm preserves the application's existing behavioral and compatibility requirements.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, SPEC-001. The digest-derived integer influences the configuration size selection, and the supplied evidence does not establish the resulting value for relevant package names or whether related values are subject to persistence, protocol, or interoperability contracts.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The digest factory algorithm belongs to the MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512.**
  The reviewed source calls the imported java.security.MessageDigest.getInstance with the literal "MD5". MD5 is not one of the three algorithms permitted by the verified specification.

- **The MessageDigest usage fully conforms to the verified MessageDigestSpec.**
  Although the source order is acquisition followed by update(byte[]) and digest(), full conformance also requires the factory algorithm to be in the specification allow-list. The literal MD5 fails that constraint.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** No source change is supported for the reported order diagnostic because the reviewed MessageDigest order already conforms. The independently confirmed MD5 algorithm constraint violation must be handled as a separately scoped remediation, preserving the established package-name-to-TYPE-to-configuration.size behavior if a migration is authorized.

- calculateChildType imports java.security.MessageDigest and obtains an instance using the literal algorithm name "MD5".
- The verified MessageDigestSpec permits the update-then-digest() branch after acquisition, but permits only SHA-256, SHA-384, and SHA-512 as factory algorithms.
- The source's MD5 factory argument fails the verified MessageDigestSpec algorithm-membership requirement.
- The source's explicit update(byte[]) followed by digest() call order matches the update-then-digest branch of the verified MessageDigestSpec protocol.
- The digest result is reduced with contentHashCode() and used to select the configuration size through TYPE1, TYPE2, and TYPE3 comparisons.
- The reported order diagnostic identifies a source-level order defect in calculateChildType.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-006, CLM-008

**Strategy:** No source change is supported for the reported order diagnostic because the reviewed MessageDigest order already conforms. The independently confirmed MD5 algorithm constraint violation must be handled as a separately scoped remediation, preserving the established package-name-to-TYPE-to-configuration.size behavior if a migration is authorized.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest computes message digests; `digest(byte[])` performs a final update and completion; digesting resets the object; reset explicitly discards accumulated input.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Algorithm suitability is application-dependent, and separate digest instances are the documented alternative when cloning is unavailable and intermediate digests are known in advance.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit output lengths; Java SE 25 mandates SHA-1, SHA-256, and SHA-384 but not SHA-512 in its MessageDigest mandatory-support table.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android API reference lists SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule specifies `java.security.MessageDigest`, enumerates the matching getInstance/update/digest event forms, requires `Get, (DWOU | (Update+, Digest))+`, and applies algorithm and buffer-range constraints.
