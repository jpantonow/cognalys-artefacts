<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5`

**Project:** `com.ounben.amaradio.debug_159.apk`  
**Class:** `com.ounben.amaradio.Utils`  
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

The MessageDigest.getInstance call selects MD5, outside the detector's accepted SHA-2 algorithm list. The subsequent digest(byte[]) sequence is permitted. C1 and C2; SRC-001, SPEC-001, RUN-001.

## Confirmed facts

- The reported factory call selects MD5, which does not satisfy the verified specification's algorithm allow-list.
- The measured call received MD5 in two application runs; the measurement does not identify which cache caller reached it.
- The reviewed use names files in the app cache directory; it is not shown to perform authentication or integrity verification.
- The rename assessment lists the declaration and two call references and reports no hard blockers.

## Unsupported hypotheses

- Cache files can be read after they were written, so the matching file name need not have been produced in the same process invocation.

## Missing evidence

- Is a cache miss for an existing file acceptable, including when download attempts fail?
- Are there documented cross-release cache compatibility requirements beyond the supplied source?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal MD5, and the runtime measurement recorded MD5 at the governed call in two runs.

### `The digest-with-input operation follows acquisition of its MessageDigest receiver.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source invokes digest(byte[]) on the result of getInstance. This is the permitted digest-with-input sequence, independently of the algorithm constraint.

## Migration assessment

**Usage kind:** `cache`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** For review, replace MD5 with SHA-256, rename the helper to reflect its algorithm, and update both callers while preserving the full hexadecimal output shape. Existing MD5-named cache files will not be found by the new lookup; do not present this as a compatible cache migration.

- The reported factory call selects MD5, which does not satisfy the verified specification's algorithm allow-list.
- The measured call received MD5 in two application runs; the measurement does not identify which cache caller reached it.
- The reviewed use names files in the app cache directory; it is not shown to perform authentication or integrity verification.
- Cache files can be read after they were written, so the matching file name need not have been produced in the same process invocation.
- The rename assessment lists the declaration and two call references and reports no hard blockers.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** For review, replace MD5 with SHA-256, rename the helper to reflect its algorithm, and update both callers while preserving the full hexadecimal output shape. Existing MD5-named cache files will not be found by the new lookup; do not present this as a compatible cache migration.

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
- [official](https://www.rfc-editor.org/rfc/rfc1321) — RFC 1321 describes the MD5 message-digest algorithm.
