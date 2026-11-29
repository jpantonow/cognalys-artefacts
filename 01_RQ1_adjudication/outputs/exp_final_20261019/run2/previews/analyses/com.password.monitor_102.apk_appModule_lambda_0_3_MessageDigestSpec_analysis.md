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
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The application DI module calls java.security.MessageDigest.getInstance with the literal "SHA-1", which is outside the MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512 (CLM-001, CLM-002).

## Confirmed facts

- The reviewed application module configures a java.security.MessageDigest instance using the literal algorithm name SHA-1.
- The SHA-1 algorithm selection violates the verified MessageDigestSpec algorithm-membership requirement.
- The application hashes a password with the injected MessageDigest, converts the digest to uppercase hexadecimal, and derives a five-character prefix.
- The derived digest prefix is transmitted in a request to an external backend endpoint.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the remote range-query service contract requires SHA-1 specifically, including its exact uppercase hexadecimal prefix representation.
- Whether the digest-derived prefix or suffix has consumers not discovered by the bounded static analysis, including persistence, protocol, or earlier-release compatibility consumers.
- Whether the password-derived digest serves a security purpose beyond the externally observable range-query workflow.
- Whether each runtime use of the shared injected MessageDigest satisfies the required receiver-specific MessageDigest event sequence.
- Which deployed Android security provider implements candidate governed algorithms.

## Predicate assessment

### `The selected MessageDigest algorithm is in the MessageDigestSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source calls java.security.MessageDigest.getInstance with the literal "SHA-1". The verified specification admits SHA-256, SHA-384, and SHA-512; SHA-1 is not a member. Runtime measurement also recorded SHA-1 reaching the governed call in 43 observed runs.

### `The governed factory call resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports java.security.MessageDigest and calls MessageDigest.getInstance("SHA-1"). The verified specification governs that exact type and factory event.

### `The digest-derived value remains within the application process.` — violated (the requirement does not hold)

Evidence IDs: SRC-006, FLOW-001. The injected MessageDigest is used to hash a password; the hexadecimal result is reduced to a five-character prefix. Static consumer analysis identifies that prefix as sent in an HTTPS request URL to api.pwnedpasswords.com.

### `Every digest computation on the provided MessageDigest follows the specification's required acquisition-and-digest event sequence.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-006, SPEC-001, FLOW-001. The supplied source establishes a factory provider and a separate injected digest(byte[]) call, but does not establish the receiver-specific runtime event sequence for each execution or all uses of the shared dependency.

### `The digest usage is limited to an internal cache or runtime discriminator with no external value consumer.` — violated (the requirement does not hold)

Evidence IDs: SRC-006, FLOW-001. A digest-derived prefix is sent to an external HTTPS endpoint, so the usage does not satisfy the no-external-consumer condition for an internal-only discriminator classification.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The digest-derived value remains within the application process.**
  The injected MessageDigest is used to hash a password; the hexadecimal result is reduced to a five-character prefix. Static consumer analysis identifies that prefix as sent in an HTTPS request URL to api.pwnedpasswords.com.

- **The digest usage is limited to an internal cache or runtime discriminator with no external value consumer.**
  A digest-derived prefix is sent to an external HTTPS endpoint, so the usage does not satisfy the no-external-consumer condition for an internal-only discriminator classification.

## Migration assessment

**Usage kind:** `external_contract`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not replace SHA-1 in this client alone. Establish whether the external range-query endpoint supports a versioned or alternative digest-prefix representation, then make a coordinated client-and-endpoint protocol migration that preserves the required prefix encoding and comparison semantics. A local SHA-256 substitution would change both digest bytes and the five-character hexadecimal prefix sent on the wire.

- The reviewed application module configures a java.security.MessageDigest instance using the literal algorithm name SHA-1.
- The SHA-1 algorithm selection violates the verified MessageDigestSpec algorithm-membership requirement.
- The application hashes a password with the injected MessageDigest, converts the digest to uppercase hexadecimal, and derives a five-character prefix.
- The derived digest prefix is transmitted in a request to an external backend endpoint.
- The external endpoint's required digest algorithm, prefix encoding, and migration compatibility are not established by the supplied evidence.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Do not replace SHA-1 in this client alone. Establish whether the external range-query endpoint supports a versioned or alternative digest-prefix representation, then make a coordinated client-and-endpoint protocol migration that preserves the required prefix encoding and comparison semantics. A local SHA-256 substitution would change both digest bytes and the five-character hexadecimal prefix sent on the wire.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update then completes; completion resets the object; `getInstance` selects an implementation through providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents standard SHA algorithm names, case-insensitive naming, output sizes, and Java SE required-algorithm information.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle provider documentation lists SHA-256, SHA-384, and SHA-512 among MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Supports the distinction between Java SE requirements and individual provider support on older platforms.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs federal agencies to transition away from SHA-1 and use SHA-2 or SHA-3 alternatives, and encourages at least SHA-256 where hash interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`, `update`, and `digest` event patterns, the event protocol, and the SHA-256/SHA-384/SHA-512 membership condition.
