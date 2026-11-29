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

The MessageDigest factory receives the literal SHA-1, outside the detector’s accepted algorithm list; the runtime report also measured SHA-1. [C1, C2]

## Confirmed facts

- The reviewed provider calls java.security.MessageDigest.getInstance with SHA-1, and the verified specification rejects that algorithm literal.
- The runtime detector measured SHA-1 at the governed call in 43 reported runs.
- A password-derived digest prefix is sent to an external range endpoint; this is not solely an in-process discriminator.

## Unsupported hypotheses

None reported.

## Missing evidence

- What algorithm and response format does the external range endpoint require?
- How do the identified callers connect the returned suffix and the network response to getHashCount?
- Are there additional consumers, stored representations, or cross-release contracts for this injected digest?
- What is the complete receiver-specific event sequence over the injected instance's lifetime?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The governed factory call passes the literal SHA-1, which is outside the verified rule's allow-list. Runtime measurement also recorded SHA-1 at that call.

### `On the HashUtils hashing path, the injected MessageDigest is acquired before digest(byte[]) is invoked.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-006, FLOW-001, SPEC-001. The Koin provider constructs the MessageDigest, and HashUtils retrieves the injected instance before invoking digest with the password bytes. A separate update is not required for this overload.

### `The complete receiver-specific MessageDigest event sequence conforms to the modeled protocol.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-006, SEQ-001. The supplied source shows acquisition and a digest(byte[]) path, but does not establish the complete lifetime trace of the injected instance.

## Migration assessment

**Usage kind:** `external_contract`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Leave SHA-1 unchanged until the endpoint’s digest contract and the caller-to-response flow are established. Assess an authorized interoperable migration rather than changing the client’s digest alone.

- The reviewed provider calls java.security.MessageDigest.getInstance with SHA-1, and the verified specification rejects that algorithm literal.
- The runtime detector measured SHA-1 at the governed call in 43 reported runs.
- A password-derived digest prefix is sent to an external range endpoint; this is not solely an in-process discriminator.
- The endpoint requires SHA-1 for interoperability.
- The evidence establishes an exploit or a specific runtime security impact from the SHA-1 selection.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Leave SHA-1 unchanged until the endpoint’s digest contract and the caller-to-response flow are established. Assess an authorized interoperable migration rather than changing the client’s digest alone.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest selects an algorithm through getInstance and computes digests through update and digest; the documented mandatory algorithms include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#messagedigest-algorithms) — SHA-1, SHA-256, SHA-384 and SHA-512 have different digest lengths.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires SHA-256 but does not list SHA-384 or SHA-512 as mandatory MessageDigest algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Oracle documents a message authentication code based on a shared secret separately from MessageDigest.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST recommends transitioning away from SHA-1 and identifies SHA-2 and SHA-3 as alternatives.
- [official](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) — Cryptographic transitions can require time for backward compatibility and interoperability.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule specifies java.security.MessageDigest, models one- and two-argument getInstance patterns, and constrains the algorithm to three named literals.
