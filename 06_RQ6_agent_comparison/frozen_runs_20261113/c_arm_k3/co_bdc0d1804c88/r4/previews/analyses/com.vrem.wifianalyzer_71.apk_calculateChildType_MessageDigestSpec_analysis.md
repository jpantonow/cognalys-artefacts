<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `calculateChildType`

**Project:** `com.vrem.wifianalyzer_71.apk`  
**Class:** `com.vrem.wifianalyzer.wifi.accesspoint.AccessPointsAdapterData`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The reported MessageDigest.getInstance call passes MD5, which is outside the detector's accepted algorithm list. Runtime observations also recorded MD5. The result is folded to an integer and compared against fixed TYPE constants, so a literal algorithm substitution is not established to preserve the discriminator. [C1; C2; C3]

## Confirmed facts

- The reported call is to java.security.MessageDigest.getInstance with the literal MD5, outside the verified rule's allow-list.
- The runtime detector measured MD5 reaching the reported call in all 99 recorded runs.
- The immediate use is a package-name-derived runtime size discriminator; the source compares its integer result with fixed constants.
- The application build declares the base application ID com.vrem.wifianalyzer and a debug suffix .BETA.
- The supplied target-class test verifies that configuration.size is assigned but does not assert its selected value.

## Unsupported hypotheses

- A security-sensitive use or exploitable impact of this digest has not been established by the supplied evidence.

## Missing evidence

- Which package names, if any, produce the fixed TYPE values under the current MD5 derivation, and what behavior do the known application IDs select?
- How is configuration.size consumed or stored beyond the assignment shown, and what behavior depends on its value?
- What are the provenance and intended compatibility contract of the shared TYPE constants, including any earlier application IDs?
- Can the relevant discriminator decisions be preserved by a client-only change? The comparison is against fixed constants, not a second value recomputed by the same method.

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal MD5 to java.security.MessageDigest.getInstance; the runtime measurement also recorded MD5 at that call.

### `On the successful digest-computation path, acquisition is followed by update(byte[]) and then digest() on the acquired MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source invokes update and digest inside the with block for the acquired instance. This assesses the call order separately from the algorithm constraint.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Establish the supported package-name-to-TYPE mappings and the behavior of both discriminator implementations before selecting a replacement. Do not assume that changing the algorithm while retaining the fixed constants preserves their decisions.

- The reported call is to java.security.MessageDigest.getInstance with the literal MD5, outside the verified rule's allow-list.
- The runtime detector measured MD5 reaching the reported call in all 99 recorded runs.
- The immediate use is a package-name-derived runtime size discriminator; the source compares its integer result with fixed constants.
- The application build declares the base application ID com.vrem.wifianalyzer and a debug suffix .BETA.
- The supplied target-class test verifies that configuration.size is assigned but does not assert its selected value.
- A security-sensitive use or exploitable impact of this digest has not been established by the supplied evidence.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5, C6

**Strategy:** Establish the supported package-name-to-TYPE mappings and the behavior of both discriminator implementations before selecting a replacement. Do not assume that changing the algorithm while retaining the fixed constants preserves their decisions.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest performs digest computations using an algorithm selected at acquisition.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java 8 requires MD5, SHA-1 and SHA-256 MessageDigest implementations.
- [official](https://docs.oracle.com/en/java/javase/14/docs/api/java.base/java/security/MessageDigest.html) — Java 14 requires SHA-1 and SHA-256 MessageDigest implementations.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5 is a recognized algorithm name, and MD5 and SHA-256 have different digest lengths.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — Standard algorithm names are preferable to provider-specific names.
- [primary](https://www.rfc-editor.org/info/rfc6151/) — MD5 is unacceptable where collision resistance is required.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — SHA-2 is permitted for applications requiring secure hashes.
- [primary](https://www.rfc-editor.org/info/rfc9530/) — HTTP digest fields support algorithm-labelled digests, preferences and multiple digests.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The declared MessageDigest Get event matches one- or two-argument getInstance forms and constrains algorithm to the three literal SHA-2 names.
