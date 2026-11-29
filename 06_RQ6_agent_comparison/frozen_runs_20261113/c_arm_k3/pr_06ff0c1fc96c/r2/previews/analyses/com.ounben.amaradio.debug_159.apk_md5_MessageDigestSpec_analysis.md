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
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

MessageDigest.getInstance receives MD5, outside the rule’s accepted SHA-2 algorithm list; the detector also observed MD5 at runtime. The digest is used to name cache files, not as an identified security control. [C1, C2, C3, C5]

## Confirmed facts

- The reviewed call uses java.security.MessageDigest with the literal algorithm MD5.
- The runtime detector measured MD5 at the governed call in two application runs; that measurement does not establish the security impact.
- The identified digest usage names app cache-directory files, rather than performing an observed digest equality check.
- The supplied evidence does not establish an adversarial security impact for this cache-key use.

## Unsupported hypotheses

- A full SHA-256 hexadecimal digest would produce a different cache-file name from a full MD5 hexadecimal digest, so existing MD5-named cache files would not be found under that new name.

## Missing evidence

- Would losing access to existing cache entries after a digest-name change be acceptable, including when a replacement network fetch is unavailable?
- Did earlier releases create cache files using the same naming convention, and is their continued accessibility required?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal MD5, which is outside the verified rule's allow-list. The runtime measurement also recorded MD5 at the governed call.

### `The digest(byte[]) call follows acquisition of the same MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source invokes digest on the object returned by getInstance. This is the permitted digest-with-input call ordering, although the acquisition's algorithm constraint is violated.

## Migration assessment

**Usage kind:** `cache`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 consistently for cache lookup and writing, with a correctly named helper and its callers updated. Existing MD5-named cache files will become cache misses; they are disposable cache entries, not durable data requiring migration.

- The reviewed call uses java.security.MessageDigest with the literal algorithm MD5.
- The runtime detector measured MD5 at the governed call in two application runs; that measurement does not establish the security impact.
- The identified digest usage names app cache-directory files, rather than performing an observed digest equality check.
- A full SHA-256 hexadecimal digest would produce a different cache-file name from a full MD5 hexadecimal digest, so existing MD5-named cache files would not be found under that new name.
- The supplied evidence does not establish an adversarial security impact for this cache-key use.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Use SHA-256 consistently for cache lookup and writing, with a correctly named helper and its callers updated. Existing MD5-named cache files will become cache misses; they are disposable cache entries, not durable data requiring migration.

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
- [official](https://www.rfc-editor.org/rfc/rfc1321) — MD5 is specified in RFC 1321.
