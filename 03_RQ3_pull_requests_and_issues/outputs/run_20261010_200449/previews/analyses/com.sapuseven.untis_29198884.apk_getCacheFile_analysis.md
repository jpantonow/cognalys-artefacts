<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getCacheFile`

**Project:** `com.sapuseven.untis_29198884.apk`  
**Class:** `com.sapuseven.untis.data.cache.DiskCache`  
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

The governed java.security.MessageDigest factory acquisition supplies the literal "MD5", which is outside the verified MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512. [CLM-001, CLM-002]

## Confirmed facts

- DiskCache.getCacheFile imports java.security.MessageDigest and calls MessageDigest.getInstance with the literal algorithm value "MD5".
- The verified MessageDigest specification applies to java.security.MessageDigest and admits SHA-256, SHA-384, and SHA-512 as algorithm values for its factory constraint.
- The reviewed method invokes digest(byte[]) on the factory result using bytes derived from key.toString(), then uses the resulting transformed value as a File name under cacheDir.
- The digest-derived filename is used by both cache reads and cache writes through getCacheFile in the examined DiskCache source.
- The specification permits digest(byte[]) after a factory acquisition without an explicit update call; therefore the absence of update in this method does not itself establish an ordering defect.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether cache entries created with the existing digest-derived filenames must remain discoverable after an application upgrade.
- Whether any unexamined code, packaged data, or external consumer relies on exact cache filenames or accesses cacheDir contents independently of DiskCache.
- What CacheKey.toString() produces and whether its output is stable across relevant releases.
- Whether SHA-256, SHA-384, or SHA-512 is available with the deployed Android runtime and configured providers.
- Whether the cache-key derivation has any security-sensitive role not represented in the supplied source.

## Predicate assessment

### `The MessageDigest factory acquisition uses an algorithm admitted by the verified specification allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source imports java.security.MessageDigest and invokes MessageDigest.getInstance with the literal "MD5". The verified specification admits only SHA-256, SHA-384, and SHA-512.

### `A MessageDigest factory acquisition precedes the one-argument digest invocation in getCacheFile.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The method assigns the factory result to md and subsequently invokes md.digest with key.toString().toByteArray() as its sole argument. The specification permits digest(byte[]) after Get without a separate update.

### `The MessageDigest factory call is resolved to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. DiskCache.kt explicitly imports java.security.MessageDigest and invokes MessageDigest.getInstance("MD5").

### `The digest-derived value does not name stored data.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-001. The digest result is converted with toHexString() and supplied as the File name under cacheDir. The same getCacheFile result receives writeBytes in put, so the derived value participates in naming data written to disk.

### `A governed replacement algorithm is supported by the deployed Android runtime and configured security providers.` — unknown (the evidence does not decide)

Evidence IDs: BUILD-001, WEB-001, WEB-002. The supplied build evidence establishes Android minSdk 21 but does not identify the deployed provider configuration or demonstrate MessageDigest availability for a candidate algorithm on that runtime.

### `Changing the digest algorithm preserves the cache-file naming contract for existing stored entries and any consumers outside the examined source.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source establishes that the digest-derived value names files, but it does not establish the cache lifecycle across upgrades or all consumers of cacheDir contents and exact filenames.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The digest-derived value does not name stored data.**
  The digest result is converted with toHexString() and supplied as the File name under cacheDir. The same getCacheFile result receives writeBytes in put, so the derived value participates in naming data written to disk.

## Migration assessment

**Usage kind:** `cache`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use the policy-preferred governed algorithm, SHA-256, while retaining the method signature, return type, and digest-value derivation shape, including the policy constraint on the number of digest bytes folded into the returned value. Generation is review-only: the reviewer must decide and preserve or explicitly authorize invalidation of pre-existing cache filenames and any cross-release consumers before publication.

- DiskCache.getCacheFile imports java.security.MessageDigest and calls MessageDigest.getInstance with the literal algorithm value "MD5".
- The verified MessageDigest specification applies to java.security.MessageDigest and admits SHA-256, SHA-384, and SHA-512 as algorithm values for its factory constraint.
- The reviewed method invokes digest(byte[]) on the factory result using bytes derived from key.toString(), then uses the resulting transformed value as a File name under cacheDir.
- The digest-derived filename is used by both cache reads and cache writes through getCacheFile in the examined DiskCache source.
- The supplied evidence does not establish whether replacing the algorithm preserves compatibility with cache entries created by earlier releases or with consumers outside the reviewed source.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-007

**Strategy:** Use the policy-preferred governed algorithm, SHA-256, while retaining the method signature, return type, and digest-value derivation shape, including the policy constraint on the number of digest bytes folded into the returned value. Generation is review-only: the reviewer must decide and preserve or explicitly authorize invalidation of pre-existing cache filenames and any cross-release consumers before publication.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest is acquired through getInstance; update contributes bytes; digest finalizes and resets; digest(byte[]) performs a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5 and the named SHA algorithms are standard MessageDigest names; implementations may support additional algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires MD5, SHA-1, and SHA-256 support.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `java.security.MessageDigest` and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`, with additional update/digest bounds constraints.
- [primary](https://www.rfc-editor.org/rfc/rfc6151.html) — MD5 is no longer acceptable where collision resistance is required, such as digital signatures.
