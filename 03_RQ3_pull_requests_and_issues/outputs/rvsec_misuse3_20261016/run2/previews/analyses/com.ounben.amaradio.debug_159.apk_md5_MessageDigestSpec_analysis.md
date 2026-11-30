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
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The reported constraint violation is caused by Utils.String.md5 calling java.security.MessageDigest.getInstance with the compile-time literal "MD5", which is outside the verified allow-list of SHA-256, SHA-384, and SHA-512.

## Confirmed facts

- Utils.String.md5 invokes java.security.MessageDigest.getInstance with the compile-time literal "MD5" and immediately invokes digest on cacheKey-derived bytes.
- MD5 does not satisfy the verified MessageDigest specification's factory-algorithm allow-list.
- The md5 method converts the digest bytes to a string and its two shown callers use that string to name files under ctx.cacheDir.
- The established use is a cache-file naming use; the supplied evidence does not establish a security-sensitive digest purpose.
- Both shown cache access paths derive the filename by recomputing the digest from cacheKey in this repository.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the MD5-derived cache filenames are consumed by code or artifacts outside the supplied resolved scope.
- Whether existing cache files must remain readable across application versions or can be safely treated as cache misses.
- Whether the md5 path is reachable in deployed runtime configurations.
- Whether any unexamined use gives the digest result a security-sensitive or externally interoperable purpose.

## Predicate assessment

### `The factory call is to the governed type java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Utils.kt imports java.security.MessageDigest and invokes MessageDigest.getInstance("MD5"). The verified specification governs java.security.MessageDigest.

### `The MessageDigest factory algorithm belongs to the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source supplies the literal "MD5" to MessageDigest.getInstance, while the verified specification permits only SHA-256, SHA-384, or SHA-512.

### `The digest computation follows a permitted Get followed by digest(byte[]) branch.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source expression evaluates MessageDigest.getInstance("MD5") and invokes digest with this.toByteArray() on its result. The verified protocol permits digest(byte[]) after Get without a distinct update call.

### `The derived digest value is used as a cache-file name in the application's cache directory.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-002, CALL-003, FLOW-001. The md5 extension encodes digest bytes as a string. Both getCacheFile and writeFileCache concatenate that value into fileName and construct File(ctx.cacheDir, fileName); the write path writes content to that file.

### `The cache filename digest is recomputed internally from cacheKey in both the cache-read and cache-write paths.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-002, CALL-003. Both getCacheFile and writeFileCache invoke cacheKey.md5() before constructing their cache-directory File objects.

### `No external or cross-release contract requires the current MD5-derived cache filename.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied source establishes cache-file naming, but does not establish whether retained cache artifacts, other releases, packaged code, or consumers outside the resolved scope require existing MD5-derived names.

### `The reported digest path is reachable in the deployed runtime with the observed algorithm value.` — unknown (the evidence does not decide)

Evidence IDs: . The source establishes the call expression but does not establish production-path reachability or deployed provider behavior.

## Migration assessment

**Usage kind:** `cache`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the MD5 factory literal with SHA-256 while preserving the return type and byte-to-string derivation shape; because the helper name states MD5, rename it to a SHA-256-accurate name and update the identified cache read/write callers. Do not add a persisted representation or implement a cache migration unless review approves the compatibility treatment for existing cache entries.

- Utils.String.md5 invokes java.security.MessageDigest.getInstance with the compile-time literal "MD5" and immediately invokes digest on cacheKey-derived bytes.
- MD5 does not satisfy the verified MessageDigest specification's factory-algorithm allow-list.
- The md5 method converts the digest bytes to a string and its two shown callers use that string to name files under ctx.cacheDir.
- Both shown cache access paths derive the filename by recomputing the digest from cacheKey in this repository.
- Whether pre-existing cache files or consumers outside the supplied resolved scope require MD5-derived filenames remains unresolved.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-006

**Strategy:** Replace the MD5 factory literal with SHA-256 while preserving the return type and byte-to-string derivation shape; because the helper name states MD5, rename it to a SHA-256-accurate name and update the identified cache read/write callers. Do not add a persisted representation or implement a cache migration unless review approves the compatibility treatment for existing cache entries.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` obtains provider implementations through `getInstance`, consumes data through `update` or `digest(byte[])`, completes through `digest`, and resets after digest completion. Its API does not define serialized or wire-level digest migration behavior.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#messagedigest-algorithms) — MD5 has a 128-bit output; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Android documents MD5, SHA-256, SHA-384, and SHA-512 as supported MessageDigest algorithms from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `SPEC java.security.MessageDigest`; its `Get` event is formed from `getInstance(algorithm)` and `getInstance(algorithm, _)`; and it constrains `algorithm` to SHA-256, SHA-384, or SHA-512 while imposing stated bounds constraints on specified overloads.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST permits SHA-2 for secure-hash applications and encourages SHA-256 at a minimum where interoperability is required.
- [official](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) — NIST transition guidance does not provide an API-level procedure for converting application-specific persisted or exchanged digest values.
