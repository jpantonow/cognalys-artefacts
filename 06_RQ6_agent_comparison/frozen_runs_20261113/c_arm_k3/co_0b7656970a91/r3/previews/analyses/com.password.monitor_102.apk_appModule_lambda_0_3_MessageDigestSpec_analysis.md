<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `appModule$lambda$0$3`

**Project:** `com.password.monitor_102.apk`  
**Class:** `com.password.monitor.koin_di.AppModuleKt`  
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

The Koin provider calls MessageDigest.getInstance with SHA-1, which violates the reported algorithm allow-list. Runtime measurements also observed SHA-1. [C1, C2, C4]

## Confirmed facts

- The reported source registers a java.security.MessageDigest created with SHA-1.
- SHA-1 reached the governed call in the reported runtime measurements across 43 runs.
- The digest is used on password bytes and a derived prefix is transmitted to a third-party range endpoint.
- The verified CrySL algorithm allow-list contains SHA-256, SHA-384 and SHA-512, not SHA-1.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does the range service require SHA-1 and the existing prefix and suffix representation?
- How do the identified callers connect the service response and locally computed suffix to getHashCount?
- Are there additional digest consumers or persisted, exported or cross-release representations outside the bounded consumer analysis?
- What complete receiver-specific MessageDigest sequences occur across its consumers?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384 or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The governed factory call passes the literal SHA-1, and runtime measurements also recorded SHA-1 at that call.

### `A digest(byte[]) call may follow acquisition without a separate update call.` — confirmed (the requirement holds)

Evidence IDs: SRC-006, SPEC-001. HashUtils invokes digest with the password bytes; the specification permits that branch without a preceding explicit update.

### `All operations on the provided MessageDigest follow the required receiver-specific call sequence.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-006, SEQ-001. The supplied source shows acquisition and one digest(byte[]) use, but does not establish every operation and execution sequence on the provided object.

## Migration assessment

**Usage kind:** `external_contract`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Keep the existing digest for the range lookup until an interoperable alternative is established. Do not assume the service requires SHA-1 or accepts SHA-256 without evidence of its contract.

- The reported source registers a java.security.MessageDigest created with SHA-1.
- SHA-1 reached the governed call in the reported runtime measurements across 43 runs.
- The digest is used on password bytes and a derived prefix is transmitted to a third-party range endpoint.
- The verified CrySL algorithm allow-list contains SHA-256, SHA-384 and SHA-512, not SHA-1.
- The supplied evidence does not establish a specific exploit or demonstrate that the external service accepts an alternative digest algorithm.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Keep the existing digest for the range lookup until an interoperable alternative is established. Do not assume the service requires SHA-1 or accepts SHA-256 without evidence of its contract.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest selects an algorithm through getInstance and computes digests through update and digest; the documented mandatory algorithms include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#messagedigest-algorithms) — SHA-1, SHA-256, SHA-384 and SHA-512 have different digest lengths.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires SHA-256 but does not list SHA-384 or SHA-512 as mandatory MessageDigest algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Oracle documents a message authentication code based on a shared secret separately from MessageDigest.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST recommends transitioning away from SHA-1 and identifies SHA-2 and SHA-3 as alternatives.
- [official](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) — Cryptographic transitions can require time for backward compatibility and interoperability.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule specifies java.security.MessageDigest, models one- and two-argument getInstance patterns, and constrains the algorithm to three named literals.
