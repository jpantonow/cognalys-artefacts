<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `SHA1`

**Project:** `de.stephanlindauer.criticalmaps_104.apk`  
**Class:** `de.stephanlindauer.criticalmaps.utils.AeSimpleSHA1`  
**Specification:** `MessageDigestSpec`  
**Decision:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`  
**Review status:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`

## Interpretation

The digest participates in an external contract. A client-only algorithm replacement is not compatible with the supplied evidence.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

MessageDigest.getInstance receives SHA-1, which violates the reported algorithm allow-list. The source and 99 measured runs corroborate the detector message (C1, C3; SRC-001, SPEC-001, RUN-001).

## Confirmed facts

- The reviewed helper returns the hexadecimal representation of a SHA-1 digest on its normal path and returns null for the two caught exceptions.
- The existing test asserts a specific SHA-1 result for the input probe.
- The reported factory call was reached with SHA-1 in the 99 measured application runs.
- The local device-token comparison does not by itself establish an authentication or security purpose.

## Unsupported hypotheses

None reported.

## Missing evidence

- What formats and cross-release behavior do the chat and location backends require for the identifier and device fields?
- Where is the JSON array passed to OtherUsersLocationModel.setFromJson produced, and can it contain identifiers from earlier app releases?
- Can any invocation reach update with an empty string or with encoded bytes shorter than text.length()?

## Predicate assessment

### `The MessageDigest factory algorithm is SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal SHA-1, and runtime measurements observed SHA-1 at the governed call in 99 runs.

### `The digest calls follow acquisition with one or more updates and then a no-argument digest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. On the normal path, the same MessageDigest receiver is acquired, updated, and finalized in that order. The separate algorithm constraint is not satisfied.

### `The update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call passes the literal zero.

### `The update length is positive whenever the call is reached.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, SRC-004, TEST-001, SPEC-001. The length is text.length(), and the method has no nonempty-input guard. The identified direct callers supply a fixed nonempty string or concatenate additional values, but the supplied evidence does not establish every possible invocation of the public method.

### `The encoded input buffer length is at least the update offset plus length whenever the call is reached.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The buffer is ISO-8859-1 encoded text, while the length is the Java string length. The supplied evidence does not establish that this range condition holds for every input.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the client digest under the supplied policy. First establish the backend and cross-release identifier contracts; a migration must preserve the required interoperability.

- The reviewed helper returns the hexadecimal representation of a SHA-1 digest on its normal path and returns null for the two caught exceptions.
- The reported factory call was reached with SHA-1 in the 99 measured application runs.
- The local device-token comparison does not by itself establish an authentication or security purpose.
- The supplied evidence does not establish that changing only the client would preserve backend or cross-release compatibility.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C3, C4, C5

**Strategy:** Do not change the client digest under the supplied policy. First establish the backend and cross-release identifier contracts; a migration must preserve the required interoperability.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest selects an algorithm through getInstance and computes digests through update and digest; the documented mandatory algorithms include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#messagedigest-algorithms) — SHA-1, SHA-256, SHA-384 and SHA-512 have different digest lengths.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires SHA-256 but does not list SHA-384 or SHA-512 as mandatory MessageDigest algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Oracle documents a message authentication code based on a shared secret separately from MessageDigest.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST recommends transitioning away from SHA-1 and identifies SHA-2 and SHA-3 as alternatives.
- [official](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) — Cryptographic transitions can require time for backward compatibility and interoperability.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule specifies java.security.MessageDigest, models one- and two-argument getInstance patterns, and constrains the algorithm to three named literals.
- [official](https://csrc.nist.gov/pubs/fips/180-4/upd1/final) — FIPS 180-4 specifies SHA-1.
