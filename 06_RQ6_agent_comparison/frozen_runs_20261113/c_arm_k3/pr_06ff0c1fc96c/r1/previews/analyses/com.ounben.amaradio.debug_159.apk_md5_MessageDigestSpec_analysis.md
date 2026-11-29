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

MessageDigest.getInstance receives the literal MD5, outside the reported algorithm allow-list; the detector message and measured runs corroborate the source. The subsequent digest(byte[]) sequence is permitted. [C1, C2; SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The reported source imports java.security.MessageDigest and calls getInstance with the literal MD5.
- Runtime measurement recorded MD5 at the governed call in two app runs; it does not establish a security impact.
- The private md5 helper has two identified call sites, both in the cache read and write methods.
- Cache reads return content from files younger than 48 hours and delete older files; cache writes store the response content in the named file.
- The digest names a disposable local cache file, not an in-memory discriminator. The file may outlive the process, so same-process-only comparison is not established.
- The repository rename assessment lists both call sites and reports no hard blocker for renaming md5.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether retaining cache hits for files created by an earlier release is a documented requirement.
- Whether this cache-key use has a demonstrated adversarial security impact.

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384 or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The governed factory call passes the literal MD5, which is outside the verified rule's allow-list.

### `After acquisition, the digest computation follows a permitted call sequence.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The returned MessageDigest receives digest(byte[]) directly after getInstance; this branch does not require a separate update call. This assesses the call order independently of the algorithm constraint.

## Migration assessment

**Usage kind:** `cache`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for both cache reads and writes, retain the full hexadecimal digest, and rename the helper and its callers. Existing MD5-named cache files will no longer be found; they may remain until cache cleanup.

- The reported source imports java.security.MessageDigest and calls getInstance with the literal MD5.
- Runtime measurement recorded MD5 at the governed call in two app runs; it does not establish a security impact.
- The private md5 helper has two identified call sites, both in the cache read and write methods.
- Cache reads return content from files younger than 48 hours and delete older files; cache writes store the response content in the named file.
- The digest names a disposable local cache file, not an in-memory discriminator. The file may outlive the process, so same-process-only comparison is not established.
- The repository rename assessment lists both call sites and reports no hard blocker for renaming md5.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5, C6

**Strategy:** Use SHA-256 for both cache reads and writes, retain the full hexadecimal digest, and rename the helper and its callers. Existing MD5-named cache files will no longer be found; they may remain until cache cleanup.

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
