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

MessageDigest.getInstance receives the literal MD5, outside the detector’s accepted algorithm list (C1, C2). The digest is folded into an integer compared with fixed TYPE constants; those constants are not recomputed by the same path (SRC-001, SRC-003, FLOW-001).

## Confirmed facts

- The reported acquisition calls java.security.MessageDigest.getInstance with the literal MD5, which is outside the verified rule's algorithm allow-list.
- The runtime measurement recorded MD5 at the governed call in all 99 reported campaign runs.
- The direct result is used as a fixed-value discriminator for a configuration size; the supplied source does not establish a security use of this digest.
- The build declares a base application ID and a debug suffix, so the package-name input may differ by build variant.
- The existing access-point data test verifies that configuration.size is assigned some value, but does not assert the specific discriminator outcome.

## Unsupported hypotheses

None reported.

## Missing evidence

- What package names and historical values do TYPE1, TYPE2, and TYPE3 represent, and which comparison outcomes are intended for the current build variants?
- How is configuration.size consumed after assignment, and must its existing behavior remain stable across releases or build variants?
- Would a different digest change the SIZE_MAX versus SIZE_MIN outcome for relevant package names? The supplied evidence does not calculate those outcomes.
- Which runtime provider handles MD5, and did the update and digest operations complete in the measured runs?

## Predicate assessment

### `The MessageDigest acquisition algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal MD5 to java.security.MessageDigest.getInstance; runtime measurement also recorded MD5 at that call.

### `After a successful acquisition, the digest is updated before the no-argument digest operation completes the computation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The Kotlin with block calls update(byte[]) and then digest() on the acquired MessageDigest. This establishes the call-order shape, independently of the invalid algorithm argument.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not change the digest in isolation. A behavior-preserving migration would need the package-name inputs associated with the fixed TYPE constants and coordination with GraphWrapper’s independent derivation.

- The reported acquisition calls java.security.MessageDigest.getInstance with the literal MD5, which is outside the verified rule's algorithm allow-list.
- The direct result is used as a fixed-value discriminator for a configuration size; the supplied source does not establish a security use of this digest.
- The build declares a base application ID and a debug suffix, so the package-name input may differ by build variant.
- The existing access-point data test verifies that configuration.size is assigned some value, but does not assert the specific discriminator outcome.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C3, C4, C5

**Strategy:** Do not change the digest in isolation. A behavior-preserving migration would need the package-name inputs associated with the fixed TYPE constants and coordination with GraphWrapper’s independent derivation.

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
