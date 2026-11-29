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

MessageDigest.getInstance receives the literal MD5, outside the detector's accepted algorithm list. The source and observed run corroborate the reported constraint violation. [C1; SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The source selects MD5, and a runtime measurement recorded MD5 at the governed call in one app run.
- The examined use compares a newly created ZIP with its reopened export destination, with null or mismatch treated as a failed verification.
- The repository's lexical rename assessment identifies three md5Hash overloads and their listed references, with no hard blocker found.

## Unsupported hypotheses

- The examined comparison is an in-process copy-verification discriminator; a security impact is not established by the comparison alone.

## Missing evidence

- What read counts can the actual InputStream implementations used by the export path return, and can an update receive a zero or out-of-range length?
- The supplied runtime trace does not establish whether an empty stream reached the no-update digest path or demonstrate a security impact.

## Predicate assessment

### `The MessageDigest algorithm is SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes the literal MD5 to java.security.MessageDigest.getInstance; MD5 is outside the verified rule's allow-list.

### `The digest is acquired before its update and digest calls.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method creates the digest before entering the read loop and calls digest() after the loop.

### `At least one update precedes each no-argument digest call.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. An input stream that immediately returns end-of-stream skips the update loop and reaches digest(). The supplied runtime evidence does not show whether that path occurred.

### `The update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call passes the literal offset 0.

### `Every update length is positive.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The length is the runtime read result. The source checks only that it is not -1; the supplied evidence does not establish all possible results of the streams used.

### `Each update range fits within its input buffer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The buffer and zero offset are known, but the supplied evidence does not establish all possible read results for the runtime stream implementations.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **At least one update precedes each no-argument digest call.**
  An input stream that immediately returns end-of-stream skips the update loop and reaches digest(). The supplied runtime evidence does not show whether that path occurred.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for both sides of the in-process comparison, retain the full digest return value, and rename the three overloads and their references consistently. The exported ZIP is unchanged; no digest is exported or persisted in the examined scope.

- The source selects MD5, and a runtime measurement recorded MD5 at the governed call in one app run.
- The examined use compares a newly created ZIP with its reopened export destination, with null or mismatch treated as a failed verification.
- The examined comparison is an in-process copy-verification discriminator; a security impact is not established by the comparison alone.
- The repository's lexical rename assessment identifies three md5Hash overloads and their listed references, with no hard blocker found.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4

**Strategy:** Use SHA-256 for both sides of the in-process comparison, retain the full digest return value, and rename the three overloads and their references consistently. The exported ZIP is unchanged; no digest is exported or persisted in the examined scope.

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
