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
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

MessageDigest.getInstance receives SHA-1, outside the reported rule's algorithm allow-list. The value was also observed in 99 runs. The resulting full digest is transmitted in identifier fields, and an inbound device field is compared with the locally generated token; the external format and continuity requirements are not established. [C1, C2, C3; SRC-001, SPEC-001, RUN-001, SRC-016]

## Confirmed facts

- The reviewed factory call uses java.security.MessageDigest with the literal SHA-1, which is outside the verified rule's allow-list.
- The reported value SHA-1 reached the governed call in 99 measured app runs.
- The usage includes transmitted identifiers and is not solely an in-process recomputed discriminator.

## Unsupported hypotheses

None reported.

## Missing evidence

- How does the service interpret, retain, or compare the transmitted identifier and device fields, and does it require the current representation?
- Where is the JSON passed to OtherUsersLocationModel.setFromJson produced, and can its device values originate from earlier app releases or other clients?
- For inputs that can reach the helper, does ISO-8859-1 encoding always produce enough bytes for the String-length update range?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal SHA-1, and the runtime measurement recorded SHA-1 at the governed call.

### `The digest calls occur in the order getInstance, update, then digest().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source uses the same MessageDigest object for update and the zero-argument digest. This establishes the structural order, separately from the failed algorithm constraint.

### `The update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The offset argument is the literal zero.

### `The update length is positive for the enumerated repository callers.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-003, SRC-004, TEST-001, SPEC-001. The production callers concatenate either Math.random() or a formatted date into the argument, and the test passes a nonempty literal.

### `The update length is positive for every invocation of the public helper.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, SRC-004, TEST-001, SPEC-001. The helper does not reject an empty string, but the supplied evidence does not establish that an empty argument reaches it.

### `The encoded input byte array is at least as long as the update offset plus length.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, SPEC-001. The byte array comes from ISO-8859-1 encoding, while the length is the String length; the supplied evidence does not settle this relationship for all input values.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Establish the service's identifier format and comparison contract, including whether values from older clients can be returned, before selecting a coordinated migration. A client-only SHA-256 substitution is not authorized by the supplied policy.

- The reviewed factory call uses java.security.MessageDigest with the literal SHA-1, which is outside the verified rule's allow-list.
- The reported value SHA-1 reached the governed call in 99 measured app runs.
- The usage includes transmitted identifiers and is not solely an in-process recomputed discriminator.
- The supplied evidence does not establish that the digest is used for authentication, adversarial integrity, or another security function.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4

**Strategy:** Establish the service's identifier format and comparison contract, including whether values from older clients can be returned, before selecting a coordinated migration. A client-only SHA-256 substitution is not authorized by the supplied policy.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest selects an algorithm through getInstance and computes digests through update and digest; the documented mandatory algorithms include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#messagedigest-algorithms) — SHA-1, SHA-256, SHA-384 and SHA-512 have different digest lengths.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires SHA-256 but does not list SHA-384 or SHA-512 as mandatory MessageDigest algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Oracle documents a message authentication code based on a shared secret separately from MessageDigest.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST recommends transitioning away from SHA-1 and identifies SHA-2 and SHA-3 as alternatives.
- [official](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) — Cryptographic transitions can require time for backward compatibility and interoperability.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule specifies java.security.MessageDigest, models one- and two-argument getInstance patterns, and constrains the algorithm to three named literals.
- [official](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.180-4.pdf) — SHA-1 is a digest algorithm standardized in NIST FIPS 180-4.
