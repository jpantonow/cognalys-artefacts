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

MessageDigest.getInstance receives the literal SHA-1, outside the detector's reported allow-list; the runtime measurement also observed SHA-1. The digest is used for identifiers transmitted in chat and location requests, not solely for an in-process discriminator. [C1; C2; C3]

## Confirmed facts

- The governed algorithm allow-list is violated independently of whether this identifier use has a demonstrated security impact.
- SHA-1 reached the governed call in 99 measured app runs.
- The digest serves identifier-related uses, including values placed in outgoing chat and location requests; it is not established as solely an in-process discriminator.
- The helper has a null-return path for NoSuchAlgorithmException or UnsupportedEncodingException.
- The existing test asserts a specific SHA-1 result, but the supplied test source does not establish that the test was executed.
- The repository rename assessment reports no hard blocker for renaming SHA1 within its stated lexical scope.

## Unsupported hypotheses

None reported.

## Missing evidence

- What requirements does the receiving backend impose on the identifier and device fields, including algorithm, length and retention across releases?
- Where does the JSON array supplied to OtherUsersLocationModel.setFromJson originate, and can it contain tokens produced by earlier app releases or other programs?
- Which runtime text values reach update, and do their ISO-8859-1 byte lengths always cover text.length()?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384 or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal SHA-1, which the verified specification excludes. The runtime measurement also recorded SHA-1 at this call.

### `On the normal computation path, the same MessageDigest instance is acquired, updated and then finalized with digest().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source calls getInstance, update and the no-argument digest in that order on md. This assesses call order separately from the algorithm constraint.

### `The update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The offset argument is the literal zero.

### `The update length is positive whenever update is called.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, SRC-004, TEST-001, SPEC-001. The length is text.length(). The helper itself has no nonempty-input guard; the supplied runtime measurement does not record text values. The enumerated direct calls use concatenated values or the nonempty test string.

### `The encoded update buffer contains at least offset plus length bytes whenever update is called.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The buffer comes from ISO-8859-1 encoding while the requested length is the Java string length. The supplied evidence does not establish the relation for every runtime input and encoding result.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not generate a client-only digest migration under the supplied policy. Establish the backend and cross-release identifier contracts before considering a separately authorized migration.

- The governed algorithm allow-list is violated independently of whether this identifier use has a demonstrated security impact.
- SHA-1 reached the governed call in 99 measured app runs.
- The digest serves identifier-related uses, including values placed in outgoing chat and location requests; it is not established as solely an in-process discriminator.
- The existing test asserts a specific SHA-1 result, but the supplied test source does not establish that the test was executed.
- The repository rename assessment reports no hard blocker for renaming SHA1 within its stated lexical scope.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C5, C6

**Strategy:** Do not generate a client-only digest migration under the supplied policy. Establish the backend and cross-release identifier contracts before considering a separately authorized migration.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest selects an algorithm through getInstance and computes digests through update and digest; the documented mandatory algorithms include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#messagedigest-algorithms) — SHA-1, SHA-256, SHA-384 and SHA-512 have different digest lengths.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires SHA-256 but does not list SHA-384 or SHA-512 as mandatory MessageDigest algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Oracle documents a message authentication code based on a shared secret separately from MessageDigest.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST recommends transitioning away from SHA-1 and identifies SHA-2 and SHA-3 as alternatives.
- [official](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) — Cryptographic transitions can require time for backward compatibility and interoperability.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule specifies java.security.MessageDigest, models one- and two-argument getInstance patterns, and constrains the algorithm to three named literals.
