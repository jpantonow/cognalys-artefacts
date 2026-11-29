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

MessageDigest.getInstance receives SHA-1, outside the detector’s accepted algorithm list; the source and recorded runs corroborate the reported constraint violation. The resulting password digest is split for an external range lookup, whose response is matched against the local suffix. [C1, C2, C3]

## Confirmed facts

- The SHA-1 factory argument is outside the verified CrySL rule's three-literal algorithm allow-list.
- SHA-1 reached the governed call in the recorded application runs.
- The digest participates in a password lookup whose prefix is sent to an external service and whose response is searched using the locally derived suffix.
- The supplied evidence does not establish that a client-only algorithm change is compatible with the service.

## Unsupported hypotheses

None reported.

## Missing evidence

- What algorithm and response representation does the external range service require, and would a client-only algorithm change preserve interoperability?
- What is the complete receiver-specific call sequence over the injected MessageDigest's lifetime?
- Are there additional consumers or persisted representations outside the supplied lexical consumer analysis?
- What runtime security impact, if any, follows from this particular SHA-1 use?

## Predicate assessment

### `The factory call targets java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source imports that type and calls its getInstance method.

### `The selected algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes SHA-1; the runtime measurement also recorded SHA-1 at the governed call.

### `A digest(byte[]) call may directly follow acquisition without a separate update call.` — confirmed (the requirement holds)

Evidence IDs: SPEC-001, SRC-006, FLOW-001. The specification permits this branch, and HashUtils calls digest with the password bytes on the injected MessageDigest.

### `Every use of the provided MessageDigest follows a permitted modeled call sequence.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-006, SEQ-001, SPEC-001. The supplied source establishes the provider and a digest(byte[]) use, but does not provide a complete receiver-specific lifetime trace.

## Migration assessment

**Usage kind:** `external_contract`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Retain the existing lookup until an interoperable, governed digest algorithm and migration target are established. A client-only SHA-256 substitution is not supported by the supplied service-contract evidence.

- The SHA-1 factory argument is outside the verified CrySL rule's three-literal algorithm allow-list.
- SHA-1 reached the governed call in the recorded application runs.
- The digest participates in a password lookup whose prefix is sent to an external service and whose response is searched using the locally derived suffix.
- The supplied evidence does not establish that a client-only algorithm change is compatible with the service.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4

**Strategy:** Retain the existing lookup until an interoperable, governed digest algorithm and migration target are established. A client-only SHA-256 substitution is not supported by the supplied service-contract evidence.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest selects an algorithm through getInstance and computes digests through update and digest; the documented mandatory algorithms include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#messagedigest-algorithms) — SHA-1, SHA-256, SHA-384 and SHA-512 have different digest lengths.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires SHA-256 but does not list SHA-384 or SHA-512 as mandatory MessageDigest algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Oracle documents a message authentication code based on a shared secret separately from MessageDigest.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST recommends transitioning away from SHA-1 and identifies SHA-2 and SHA-3 as alternatives.
- [official](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) — Cryptographic transitions can require time for backward compatibility and interoperability.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule specifies java.security.MessageDigest, models one- and two-argument getInstance patterns, and constrains the algorithm to three named literals.
- [official](https://csrc.nist.gov/pubs/fips/180-4/upd1/final) — The NIST Secure Hash Standard, FIPS 180-4, specifies SHA-1.
