<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5`

**Project:** `com.idunnololz.summit.fdroid.debug_355.apk`  
**Class:** `com.idunnololz.summit.cache.SimpleDiskCache`  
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

the observed call sequence is not one MessageDigestSpec accepts, after a creation the specification refused

## Confirmed cause

MessageDigest.getInstance("MD5") violates the MessageDigestSpec Get-event algorithm allow-list. Because this acquisition is not a permitted Get event, the otherwise structurally ordered update(byte[]) and digest() calls cannot satisfy the required Get–Update–Digest protocol path reported as an order violation.

## Confirmed facts

- SimpleDiskCache.md5 creates a java.security.MessageDigest using the literal algorithm name "MD5", updates it with UTF-8 bytes of its string argument, and completes it with zero-argument digest().
- The supplied MessageDigestSpec governs java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 for its Get event.
- The reviewed method does not meet the supplied specification's algorithm-membership requirement because its factory argument is the literal "MD5".
- The structural source sequence in md5 is acquisition, update(byte[]), then zero-argument digest() on the same local receiver.
- The MD5-derived string is used by SimpleDiskCache as an internal cache key for DiskLruCache operations.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact MessageDigestSpec revision and detector event trace produced the reported order diagnostic?
- Does the deployed Android runtime and configured provider support MD5 on all supported devices?
- Is the md5 path reached in production, and what values are supplied as cache keys at runtime?
- Do cache files survive application updates or otherwise impose backward-compatibility requirements on the MD5-derived key mapping?
- Does any code outside the supplied scope depend on the exact digest string, its encoding, or its length?
- Does this digest have any security-sensitive purpose beyond internal cache indexing?

## Predicate assessment

### `The MessageDigest factory algorithm belongs to the supplied MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed method calls MessageDigest.getInstance with the literal "MD5", while the supplied specification permits only SHA-256, SHA-384, and SHA-512.

### `The zero-argument digest operation is preceded on the same MessageDigest receiver by a MessageDigest acquisition and at least one modeled update operation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. In md5, local receiver m is assigned from MessageDigest.getInstance("MD5"), then receives update(byte[]), followed by digest(). The source contains no intervening branch or reassignment of m.

### `The complete source path satisfies the supplied MessageDigestSpec Get–Update–Digest protocol requirements.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Although the source-level acquisition, update, and digest calls are structurally ordered, the MD5 factory argument does not satisfy the specification's required Get algorithm predicate. Consequently, this path cannot satisfy the supplied specification as a permitted Get–Update–Digest path.

### `A configured deployed runtime provider supports the MD5 algorithm requested by this method.` — unknown (the evidence does not decide)

Evidence IDs: . The source requests MD5, but the supplied repository and specification evidence do not identify the deployed Android runtime or configured provider.

### `The md5 method is reached on a production runtime path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALL-001. The source establishes a local caller through toInternalKey and cache operations, but it does not establish production execution or runtime reachability.

### `Changing the digest algorithm would preserve the cache-key mapping and compatibility of existing cache entries.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The digest result becomes the internal DiskLruCache key. The supplied evidence does not establish cache lifetime, retained entries across versions, or an application-level migration/invalidating contract.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The MessageDigest factory algorithm belongs to the supplied MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512.**
  The reviewed method calls MessageDigest.getInstance with the literal "MD5", while the supplied specification permits only SHA-256, SHA-384, and SHA-512.

## Migration assessment

**Usage kind:** `cache`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the disallowed MD5 factory algorithm in SimpleDiskCache.md5 with the allow-listed SHA-256 while preserving the existing UTF-8 input, update/digest lifecycle, and internal cache-key use. This intentionally changes the derived cache-key mapping; release approval must establish whether cache invalidation is acceptable or whether compatibility handling is required.

- SimpleDiskCache.md5 creates a java.security.MessageDigest using the literal algorithm name "MD5", updates it with UTF-8 bytes of its string argument, and completes it with zero-argument digest().
- The supplied MessageDigestSpec governs java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 for its Get event.
- The reviewed method does not meet the supplied specification's algorithm-membership requirement because its factory argument is the literal "MD5".
- The structural source sequence in md5 is acquisition, update(byte[]), then zero-argument digest() on the same local receiver.
- The MD5-derived string is used by SimpleDiskCache as an internal cache key for DiskLruCache operations.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Replace the disallowed MD5 factory algorithm in SimpleDiskCache.md5 with the allow-listed SHA-256 while preserving the existing UTF-8 input, update/digest lifecycle, and internal cache-key use. This intentionally changes the derived cache-key mapping; release approval must establish whether cache invalidation is acceptable or whether compatibility handling is required.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Documents MessageDigest creation, update/finalization methods, reset semantics, and MessageDigest.isEqual behavior.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Contains `SPEC java.security.MessageDigest`, the Get/Update/DWOU/DWU event declarations, `ORDER` expression, and constraints.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents recognized MessageDigest standard names and their digest lengths.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Documents the Java SE 8 MessageDigest API and its required algorithm baseline.
