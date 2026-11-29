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
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

DiskCache.getCacheFile calls java.security.MessageDigest.getInstance with the literal "MD5", which is outside the governing rule's allowed algorithm set {SHA-256, SHA-384, SHA-512}.

## Confirmed facts

- DiskCache.getCacheFile acquires java.security.MessageDigest with the literal algorithm name MD5 and digests the byte representation of the supplied CacheKey string.
- MD5 reached the governed call at DiskCache.kt:62 in each of 55 reported application runs measured by the runtime detector.
- The digest-derived hexadecimal value is used to name disk-cache files that DiskCache.get reads and DiskCache.put writes.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether cache-file names produced by earlier releases are required to remain readable.
- Whether any consumer outside the examined repository observes or depends on the digest-derived filenames.
- Whether the cache-key digest has a security-sensitive role beyond the identified cache-file naming use.
- Whether the deployed runtime and provider configuration support any prospective governed replacement algorithm is not established by the supplied Android build configuration.

## Predicate assessment

### `The MessageDigest acquisition in DiskCache.getCacheFile resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The target source explicitly imports java.security.MessageDigest and invokes MessageDigest.getInstance("MD5").

### `The algorithm selected at the governed MessageDigest factory call is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source supplies the literal "MD5" to MessageDigest.getInstance, while the verified MessageDigest specification admits only SHA-256, SHA-384, and SHA-512. Runtime measurement also recorded MD5 reaching the governed call in 55 runs.

### `A permitted digest-computation event follows MessageDigest acquisition in getCacheFile.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source acquires the MessageDigest instance and directly invokes digest with key.toString().toByteArray(). The specification permits digest(byte[]) after Get without a separate update call.

## Migration assessment

**Usage kind:** `cache`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the governed MD5 acquisition with SHA-256 while preserving the method signature, return type, and digest-derivation shape. Because the derived value names disk-cache files, publication requires a reviewer-approved explicit policy for legacy MD5-named entries, such as intentional cache invalidation/versioning or a compatible migration. Retaining MD5 solely to find legacy cache entries is excluded by the supplied case_policy.

- DiskCache.getCacheFile acquires java.security.MessageDigest with the literal algorithm name MD5 and digests the byte representation of the supplied CacheKey string.
- MD5 reached the governed call at DiskCache.kt:62 in each of 55 reported application runs measured by the runtime detector.
- The digest-derived hexadecimal value is used to name disk-cache files that DiskCache.get reads and DiskCache.put writes.
- The supplied evidence does not establish whether changing the digest-derived cache filename preserves compatibility with cache files from earlier releases or external consumers.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005

**Strategy:** Replace the governed MD5 acquisition with SHA-256 while preserving the method signature, return type, and digest-derivation shape. Because the derived value names disk-cache files, publication requires a reviewer-approved explicit policy for legacy MD5-named entries, such as intentional cache invalidation/versioning or a compatible migration. Retaining MD5 solely to find legacy cache entries is excluded by the supplied case_policy.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; callers obtain an instance, update it or use `digest(byte[])`, and complete it with `digest`. Provider availability affects `getInstance`; SHA-256 and SHA-384 are required platform algorithms while SHA-512 is not stated as universally required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented output sizes of 128, 256, 384, and 512 bits, respectively.
- [official](https://docs.oracle.com/en/java/javase/25/security/security-developer-guide.pdf) — Use standard algorithm names because provider aliases may differ; algorithm choice should be based on current guidance and task appropriateness.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle JDK 25 documents MD5, SHA-256, SHA-384, and SHA-512 among SUN-provider `MessageDigest` algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped as `SPEC java.security.MessageDigest`; it models specified `getInstance`, `update`, and `digest` patterns and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — NIST SP 800-131A Rev. 2 identifies SHA-2-family hash functions, including SHA-256, SHA-384, and SHA-512, as acceptable for hash-function applications within its stated guidance.
- [primary](https://www.rfc-editor.org/rfc/rfc1321) — RFC 1321 specifies MD5, which takes an arbitrarily long message and produces a 128-bit (16-byte) digest.
- [official](https://docs.oracle.com/en/java/javase/20/docs/specs/security/standard-names.html) — Java’s standard algorithm names include MD5, SHA-256, SHA-384, and SHA-512 for MessageDigest; MD5 is identified with RFC 1321.
