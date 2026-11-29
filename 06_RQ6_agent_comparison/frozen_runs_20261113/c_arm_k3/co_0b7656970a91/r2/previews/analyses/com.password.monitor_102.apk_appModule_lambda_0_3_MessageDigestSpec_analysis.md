<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `appModule$lambda$0$3`

**Project:** `com.password.monitor_102.apk`  
**Class:** `com.password.monitor.koin_di.AppModuleKt`  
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
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

MessageDigest.getInstance receives the literal SHA-1, outside the reported algorithm allowlist; runtime measurement also recorded SHA-1 (C1, C2; SRC-001, RUN-001, SPEC-001).

## Confirmed facts

- The reported source invokes java.security.MessageDigest.getInstance with the literal SHA-1.
- The runtime measurement recorded SHA-1 at the governed call in 43 runs.
- A password-derived prefix is sent to a public range API; this is not established as a solely in-process discriminator.

## Unsupported hypotheses

None reported.

## Missing evidence

- What algorithm and response representation does the external range endpoint require?
- Which callers connect getHashPrefixAndSuffix, getHashes, and getHashCount, and what values do they pass?
- Are there additional consumers or persisted or cross-release representations of the derived digest?
- What is the complete receiver-specific MessageDigest event sequence across its uses?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The governed factory call explicitly passes SHA-1, which is outside the verified rule's allow-list. Runtime measurement also recorded SHA-1 at that call.

### `The injected MessageDigest follows the complete modeled Get-and-digest call sequence.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-006, FLOW-001, SPEC-001. The provider contains Get, and HashUtils contains digest(byte[]) on an injected MessageDigest. The supplied evidence does not establish the complete receiver-specific sequence across all uses.

## Migration assessment

**Usage kind:** `external_contract`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Retain SHA-1 until the service contract and all relevant consumers are established. Do not substitute SHA-256 solely in the client without an authorized, compatible migration.

- The reported source invokes java.security.MessageDigest.getInstance with the literal SHA-1.
- The runtime measurement recorded SHA-1 at the governed call in 43 runs.
- A password-derived prefix is sent to a public range API; this is not established as a solely in-process discriminator.
- The algorithm violation establishes an exploitable runtime security impact.
- The endpoint requires SHA-1 for interoperability.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Retain SHA-1 until the service contract and all relevant consumers are established. Do not substitute SHA-256 solely in the client without an authorized, compatible migration.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest selects an algorithm through getInstance and computes digests through update and digest; the documented mandatory algorithms include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#messagedigest-algorithms) — SHA-1, SHA-256, SHA-384 and SHA-512 have different digest lengths.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires SHA-256 but does not list SHA-384 or SHA-512 as mandatory MessageDigest algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Oracle documents a message authentication code based on a shared secret separately from MessageDigest.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST recommends transitioning away from SHA-1 and identifies SHA-2 and SHA-3 as alternatives.
- [official](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) — Cryptographic transitions can require time for backward compatibility and interoperability.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule specifies java.security.MessageDigest, models one- and two-argument getInstance patterns, and constrains the algorithm to three named literals.
