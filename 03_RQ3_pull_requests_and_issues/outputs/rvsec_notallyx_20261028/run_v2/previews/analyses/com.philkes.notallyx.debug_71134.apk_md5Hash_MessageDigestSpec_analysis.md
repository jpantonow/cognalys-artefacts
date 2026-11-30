<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5Hash`

**Project:** `com.philkes.notallyx.debug_71134.apk`  
**Class:** `com.philkes.notallyx.utils.IOExtensionsKt`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The governed java.security.MessageDigest.getInstance call in InputStream.md5Hash passes the literal "MD5", which violates MessageDigestSpec's SHA-256/SHA-384/SHA-512 algorithm constraint.

## Confirmed facts

- InputStream.md5Hash uses java.security.MessageDigest with the literal MD5, updates it from an InputStream, and returns the completed digest bytes.
- MD5 does not satisfy the verified MessageDigestSpec factory-algorithm allow-list.
- A runtime measurement recorded MD5 reaching the governed factory call at IOExtensions.kt:573 in one application run.
- The identified use compares independently recomputed digests of a temporary ZIP file and the destination URI after the ZIP has been written, and handles a mismatch by retrying or throwing.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether every feasible InputStream.md5Hash execution performs at least one update before digest(), as required by the update-then-digest specification branch.
- Whether every runtime value of bytes satisfies the specification's positive-length and range predicates for update(byte[], int, int).
- Whether any out-of-scope external, persisted, protocol, or earlier-release consumer requires MD5-compatible digest output.
- Whether the identified post-write equality check is security-sensitive or merely a non-adversarial runtime discriminator.
- Whether supplied or unexamined tests directly cover the source-versus-destination digest comparison's match and mismatch behavior.

## Predicate assessment

### `The governed factory call resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports java.security.MessageDigest and invokes MessageDigest.getInstance in InputStream.md5Hash; the specification governs java.security.MessageDigest.

### `The selected MessageDigest algorithm belongs to the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source literal supplied to MessageDigest.getInstance is "MD5", which is outside the verified specification allow-list. A runtime measurement also recorded MD5 at this governed call.

### `The MessageDigest factory acquisition occurs before the source-level update and digest operations in InputStream.md5Hash.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The method creates the digest before entering the read/update loop and calls digest.digest() after that loop.

### `Every execution of InputStream.md5Hash that completes a digest follows the specification's update-then-digest branch with at least one update.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The update call occurs only while the input stream read result is not -1. The supplied source does not establish whether an execution reaches digest() without an update, such as for an empty stream.

### `Each update(byte[], offset, length) invocation satisfies the specification's required bounds and positive-length predicates.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source passes buffer, offset 0, and the runtime read result bytes. The supplied evidence does not establish the range and positivity conditions for every execution.

### `The method name md5Hash accurately identifies the algorithm implemented by the InputStream helper.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. InputStream.md5Hash calls MessageDigest.getInstance with the literal "MD5".

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Subject to reviewer approval of the required rename-safety decision, introduce a correctly named SHA-256 helper, migrate every resolved internal caller from the MD5-named helper and wrappers to that route, and retire or rename the MD5-named helper. Preserve the InputStream/File/Context derivation shape and the post-write equality comparison so both values continue to be recomputed through the same in-process algorithm.

- InputStream.md5Hash uses java.security.MessageDigest with the literal MD5, updates it from an InputStream, and returns the completed digest bytes.
- MD5 does not satisfy the verified MessageDigestSpec factory-algorithm allow-list.
- The identified use compares independently recomputed digests of a temporary ZIP file and the destination URI after the ZIP has been written, and handles a mismatch by retrying or throwing.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-004

**Strategy:** Subject to reviewer approval of the required rename-safety decision, introduce a correctly named SHA-256 helper, migrate every resolved internal caller from the MD5-named helper and wrappers to that route, and retire or rename the MD5-named helper. Preserve the InputStream/File/Context derivation shape and the post-write equality comparison so both values continue to be recomputed through the same in-process algorithm.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Documents MessageDigest as a message-digest engine and documents `digest(byte[])` as final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#messagedigest-algorithms) — Lists MD5 as 128 bits and SHA-256, SHA-384, and SHA-512 as 256, 384, and 512 bits, respectively.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — States Java SE 8 required support for MD5, SHA-1, and SHA-256.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/SunProviders.html) — Lists SHA-256, SHA-384, and SHA-512 among SUN-provider MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/crypto/CryptoSpec.html) — Advises use of standard algorithm names rather than provider-specific aliases and advises against specifying a provider unless known available.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — States SHA-2 may be used for applications employing secure hash algorithms and encourages SHA-256 at minimum where interoperability is required.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — States SHA-2 hash functions are acceptable for all hash-function applications and describes MACs as keyed mechanisms that can provide data-integrity and source-authentication assurance.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Scopes the specification to `java.security.MessageDigest`; declares the `getInstance`, `update`, and `digest` events; and constrains `algorithm` to SHA-256, SHA-384, or SHA-512.
- [primary](https://www.rfc-editor.org/rfc/rfc1321) — RFC 1321 specifies the MD5 message-digest algorithm and describes its output as a 128-bit message digest.
