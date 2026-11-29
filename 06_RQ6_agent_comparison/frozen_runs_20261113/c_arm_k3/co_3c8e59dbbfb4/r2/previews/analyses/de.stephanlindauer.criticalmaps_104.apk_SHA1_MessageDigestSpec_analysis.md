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

MessageDigest.getInstance receives the literal SHA-1, outside the reported algorithm allow-list; the same value was recorded at runtime (C1, C2; SRC-001, SPEC-001, RUN-001).

## Confirmed facts

- The source selects SHA-1, which is outside the verified rule's exact algorithm allow-list.
- SHA-1 reached the governed call in 99 recorded application runs.
- The digest is used to construct chat and device identifiers, including values sent outside the process; it is not established to be solely an in-process cache or discriminator.
- The device token is also used to filter a matching received location.
- The existing test asserts a specific SHA-1 result for the input probe.

## Unsupported hypotheses

None reported.

## Missing evidence

- What identifier formats and cross-release behavior do the backend and any other consumers require?
- What is the provenance and retention period of received device values?
- Can runtime chat inputs produce an encoded byte array shorter than text.length() on the deployed Android runtime?
- Who operates the endpoint receiving the requests?

## Predicate assessment

### `The MessageDigest factory algorithm is SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The governed factory call passes the literal SHA-1; the same value reached it in the recorded runtime measurements.

### `On a successful computation path, the factory call is followed by update and then digest().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The same MessageDigest receiver is used in that source order. This ordering does not make the SHA-1 acquisition satisfy the algorithm constraint.

### `The update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The offset argument is the literal 0.

### `The update length is positive for the inventoried direct call sites.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-003, SRC-004, TEST-001, SPEC-001. The chat caller appends a numeric random value, the device caller appends a formatted date, and the test supplies a nonempty literal. The helper itself does not reject an empty string.

### `The encoded input array length is at least the update offset plus the update length for every input that reaches the call.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, SPEC-001. The length is text.length(), while the buffer is an ISO-8859-1 encoding of text. The supplied evidence does not establish the relevant runtime input characters and encoded lengths for all calls.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the transmitted identifiers client-only. Establish the server and supported-client contracts before considering a coordinated digest transition.

- The source selects SHA-1, which is outside the verified rule's exact algorithm allow-list.
- SHA-1 reached the governed call in 99 recorded application runs.
- The digest is used to construct chat and device identifiers, including values sent outside the process; it is not established to be solely an in-process cache or discriminator.
- The device token is also used to filter a matching received location.
- A security impact or an authentication purpose for these digest values has not been established.
- The existing test asserts a specific SHA-1 result for the input probe.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5, C6

**Strategy:** Do not change the transmitted identifiers client-only. Establish the server and supported-client contracts before considering a coordinated digest transition.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest selects an algorithm through getInstance and computes digests through update and digest; the documented mandatory algorithms include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#messagedigest-algorithms) — SHA-1, SHA-256, SHA-384 and SHA-512 have different digest lengths.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires SHA-256 but does not list SHA-384 or SHA-512 as mandatory MessageDigest algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Oracle documents a message authentication code based on a shared secret separately from MessageDigest.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST recommends transitioning away from SHA-1 and identifies SHA-2 and SHA-3 as alternatives.
- [official](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) — Cryptographic transitions can require time for backward compatibility and interoperability.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule specifies java.security.MessageDigest, models one- and two-argument getInstance patterns, and constrains the algorithm to three named literals.
- [official](https://csrc.nist.gov/files/pubs/fips/180-4/final/docs/fips180-4.pdf) — SHA-1 produces a 160-bit digest.
