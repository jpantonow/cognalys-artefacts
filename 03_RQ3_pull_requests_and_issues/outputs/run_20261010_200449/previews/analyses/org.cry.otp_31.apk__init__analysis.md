<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `<init>`

**Project:** `org.cry.otp_31.apk`  
**Class:** `org.cry.otp.MD5`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The constructor calls resolved java.security.MessageDigest.getInstance with the compile-time literal "MD5", violating the MessageDigest rule's algorithm constraint requiring SHA-256, SHA-384, or SHA-512.

## Confirmed facts

- org.cry.otp.MD5 constructs a java.security.MessageDigest using the literal algorithm "MD5", updates it with bytes derived from its String constructor argument, and completes the digest with zero-argument digest().
- The constructor converts every byte returned by md.digest() into lowercase hexadecimal text, stores that text in the final hex field, and exposes it through asHex().
- The verified MessageDigest specification governs java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 for its factory-algorithm constraint.
- The repository sources show MD5-derived values used for an mOTP secret display and for mOTP result generation; the latter result is displayed and supplied to ClipboardManager by Home.

## Unsupported hypotheses

- The use may be security-relevant because it derives an mOTP value from seed, time-derived epoch data, and PIN, but the supplied evidence does not establish the security role or an adversarial impact.

## Missing evidence

- Whether mOTP-derived output is subject to an external interoperability, authentication, or prior-release compatibility contract.
- Whether a governed replacement algorithm is available through the providers configured on supported deployed Android runtimes.
- Whether changing digest output values and length would preserve the Profiles secret-display and mOTP behavioral expectations.
- Whether mOTP generation and the Profiles derived-secret display have test coverage outside the supplied TOTP/Base32 test source.

## Predicate assessment

### `The constructor's MessageDigest factory call resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The source imports java.security.MessageDigest and calls MessageDigest.getInstance("MD5"); the resolved binding identifies java.security.MessageDigest as the unique external receiver type.

### `The selected MessageDigest algorithm is in the verified rule allow-list {"SHA-256", "SHA-384", "SHA-512"}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The constructor passes the compile-time literal "MD5" to the resolved MessageDigest factory. The verified specification admits only SHA-256, SHA-384, and SHA-512.

### `The constructor source-orders md.update(...) and zero-argument md.digest() after assignment of md from MessageDigest.getInstance(...).` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. Within the try block, md is assigned from getInstance, then md.update(string.getBytes()) is called, followed by md.digest(). The resolved bindings identify all three calls as java.security.MessageDigest operations.

### `A provider supporting the selected governed replacement algorithm is available in the deployed Android runtime configuration.` — unknown (the evidence does not decide)

Evidence IDs: BUILD-001, WEB-001. The supplied build context establishes only minSdkVersion 21. It does not identify the deployed provider set or establish availability of any candidate governed algorithm on that runtime.

### `Any value required to agree with the mOTP-derived result is produced internally by the same repository code path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-005, SRC-008. The supplied sources show generation and local display/clipboard handling, but do not identify whether another application, service, device, protocol participant, or earlier release verifies or otherwise depends on the generated value.

### `The digest use has been classified as a cache or runtime discriminator rather than an external contract, persisted identifier, or security-relevant value.` — unknown (the evidence does not decide)

Evidence IDs: SRC-003, SRC-005, SRC-008. The digest is used to derive a displayed secret and mOTP result, and the mOTP result is placed on the clipboard. These facts do not establish a cache/runtime-discriminator classification or exclude an external or security-relevant contract.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Generate the review-only multi-file migration using a correctly named governed-algorithm implementation and migrate its callers, preserving the existing method signatures, return types, truncation use, and derivation shape required by the policy. The patch must not publish until a reviewer decides the unresolved mOTP compatibility contract, rename-safe migration authorization, and deployed Android provider behavior.

- org.cry.otp.MD5 constructs a java.security.MessageDigest using the literal algorithm "MD5", updates it with bytes derived from its String constructor argument, and completes the digest with zero-argument digest().
- The verified MessageDigest specification governs java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 for its factory-algorithm constraint.
- The repository sources show MD5-derived values used for an mOTP secret display and for mOTP result generation; the latter result is displayed and supplied to ClipboardManager by Home.
- The supplied evidence does not establish whether mOTP-derived values must interoperate with an external verifier or a prior-release value format.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-003, C-004, C-005

**Strategy:** Generate the review-only multi-file migration using a correctly named governed-algorithm implementation and migrate its callers, preserving the existing method signatures, return types, truncation use, and derivation shape required by the policy. The patch must not publish until a reviewer decides the unresolved mOTP compatibility contract, rename-safe migration authorization, and deployed Android provider behavior.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` selects a provider implementation; `digest(byte[])` is a final update followed by completion; completion resets state; and provider/algorithm support governs availability.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — Message-digest input may be supplied through `update` or `digest(byte[])`; a MAC incorporates a secret key and is distinct from an unkeyed message digest.
- [official](https://docs.oracle.com/en/java/javase/12/docs/specs/security/standard-names.html) — MD5 has known cryptanalytic weaknesses; support requirements do not rate security; and documented digest output sizes include MD5 at 128 bits, SHA-256 at 32 bytes, and SHA-512 at 64 bytes.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/MessageDigest.html) — Every Java-platform implementation is required to support SHA-1 and SHA-256 in the Java SE 17 API documentation.
- [official](https://docs.oracle.com/en/java/javase/17/security/oracle-providers.html) — The Oracle JDK 17 SUN provider documents MD5, SHA-256, SHA-384, and SHA-512 among its message-digest algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`; matches the listed `getInstance`, `update`, and `digest` event patterns; requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`; and uses protocol `Get, (DWOU | (Update+, Digest))+`.
