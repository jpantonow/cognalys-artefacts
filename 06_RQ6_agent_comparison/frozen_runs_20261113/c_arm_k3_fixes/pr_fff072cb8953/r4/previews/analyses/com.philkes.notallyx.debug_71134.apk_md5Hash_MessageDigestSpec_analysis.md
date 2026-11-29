<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5Hash`

**Project:** `com.philkes.notallyx.debug_71134.apk`  
**Class:** `com.philkes.notallyx.utils.IOExtensionsKt`  
**Specification:** `MessageDigestSpec`  
**Decision:** `SAFE_INTERNAL_DIGEST_MIGRATION`  
**Review status:** `SAFE_INTERNAL_DIGEST_MIGRATION`

## Interpretation

The LLM analysis was not available as valid JSON.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

MessageDigest.getInstance receives the literal MD5, which is outside the detector's accepted algorithm list. The runtime report also observed MD5 at that call. [C1, C2; SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The reviewed factory call uses MD5, outside the verified rule's literal algorithm allow-list.
- The runtime detector measured MD5 at the governed call in one explored run.
- The export comparison guards against null or I/O problems when reopening the exported ZIP; a null digest or mismatch triggers a retry when enabled, otherwise an exception.
- The examined digest use is an in-process export-copy discriminator, rather than an established authentication mechanism.
- The repository rename assessment found no hard blocker for the three md5Hash overloads and their listed references.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which stream implementations and read return values occur on the file and content-provider paths, including any zero-length reads?
- Whether the comparison is relied on for an adversarial security purpose is not established.

## Predicate assessment

### `The MessageDigest factory algorithm is SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal MD5 to java.security.MessageDigest.getInstance. A runtime measurement also recorded MD5 at that call.

### `Each no-argument digest call follows at least one update on the same digest after acquisition.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The update is inside a loop skipped when the first read returns -1. An empty input stream therefore reaches digest() without an update.

### `Each update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call uses the literal offset 0.

### `Each update length is positive and fits within the buffer from the supplied offset.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The length is the runtime result of reading into the buffer. The supplied runtime observation does not include read counts or identify the stream implementations.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Each no-argument digest call follows at least one update on the same digest after acquisition.**
  The update is inside a loop skipped when the first read returns -1. An empty input stream therefore reaches digest() without an update.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for both in-process comparisons, return the full digest, and rename all three md5Hash overloads and their references together. Do not persist or transmit the digest.

- The reviewed factory call uses MD5, outside the verified rule's literal algorithm allow-list.
- The runtime detector measured MD5 at the governed call in one explored run.
- The export comparison guards against null or I/O problems when reopening the exported ZIP; a null digest or mismatch triggers a retry when enabled, otherwise an exception.
- The examined digest use is an in-process export-copy discriminator, rather than an established authentication mechanism.
- The repository rename assessment found no hard blocker for the three md5Hash overloads and their listed references.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Use SHA-256 for both in-process comparisons, return the full digest, and rename all three md5Hash overloads and their references together. Do not persist or transmit the digest.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest performs digest computations using an algorithm selected at acquisition.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java 8 requires MD5, SHA-1 and SHA-256 MessageDigest implementations.
- [official](https://docs.oracle.com/en/java/javase/14/docs/api/java.base/java/security/MessageDigest.html) — Java 14 requires SHA-1 and SHA-256 MessageDigest implementations.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5 is a recognized algorithm name, and MD5 and SHA-256 have different digest lengths.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — Standard algorithm names are preferable to provider-specific names.
- [primary](https://www.rfc-editor.org/info/rfc6151/) — MD5 is unacceptable where collision resistance is required.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — SHA-2 is permitted for applications requiring secure hashes.
- [primary](https://www.rfc-editor.org/info/rfc9530/) — HTTP digest fields support algorithm-labelled digests, preferences and multiple digests.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The declared MessageDigest Get event matches one- or two-argument getInstance forms and constrains algorithm to the three literal SHA-2 names.
