<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5`

**Project:** `com.ounben.amaradio.debug_159.apk`  
**Class:** `com.ounben.amaradio.Utils`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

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

The resolved java.security.MessageDigest.getInstance call receives the compile-time literal "MD5", which violates the MessageDigest specification's SHA-256/SHA-384/SHA-512 algorithm constraint.

## Confirmed facts

- Utils.md5 invokes java.security.MessageDigest.getInstance with the literal algorithm name "MD5" and completes a digest over this.toByteArray().
- The verified MessageDigest specification governs java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 as factory algorithm values.
- The MD5 literal at the resolved MessageDigest factory call does not satisfy the verified specification's algorithm allow-list.
- The direct digest(byte[]) branch used by Utils.md5 is a permitted MessageDigest protocol branch after factory acquisition; no explicit update call is required for that branch.
- The derived hexadecimal digest contributes to names of files in the application's cache directory for both cache reads and cache writes.
- The examined source establishes cache-key usage but does not establish a security-sensitive purpose for this digest.
- Changing the digest algorithm would change the resulting digest value and output length relative to MD5.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether existing MD5-named cache files must remain readable after an application upgrade or can be safely invalidated.
- Whether any unexamined component, external tool, backup/restore path, or prior release consumes the cache-file naming scheme.
- Whether the cacheKey values or resulting file names are subject to an external or cross-release contract.
- Whether the digest has any security-sensitive role beyond the established cache-file naming role.
- Which configured security provider and runtime policy apply on deployed devices.

## Predicate assessment

### `The factory invocation resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The target source imports java.security.MessageDigest and invokes MessageDigest.getInstance("MD5"); call-binding evidence resolves this invocation uniquely to java.security.MessageDigest.getInstance.

### `The MessageDigest factory algorithm belongs to the specification allow-list {"SHA-256", "SHA-384", "SHA-512"}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The resolved factory call receives the compile-time literal "MD5", while the verified specification allows only SHA-256, SHA-384, and SHA-512.

### `A permitted digest-computation branch follows acquisition of the same MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source chain invokes getInstance("MD5") and then digest(this.toByteArray()). Call-binding evidence identifies digest as java.security.MessageDigest.digest(byte[]), and the verified protocol permits digest(byte[]) directly after Get.

### `The derived digest value is not used to name stored data.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, FLOW-001, CALL-002, CALL-003. The hexadecimal result of cacheKey.md5() is concatenated into fileName and passed to File(ctx.cacheDir, fileName) in both cache reads and writes. The derived-value-consumer analysis classifies these as persistence consumers.

### `The digest use has an established security-sensitive purpose.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, FLOW-001, SPEC-001. The supplied source establishes use as part of cache-file naming, but does not establish that the digest performs authentication, integrity verification, password storage, key derivation, or another security-sensitive function.

### `The deployed runtime provider supports the selected algorithm and the relevant governed replacement algorithms.` — unknown (the evidence does not decide)

Evidence IDs: BUILD-001, WEB-003. The build evidence establishes Android minSdk 26, and Android documentation states support for MD5 and SHA-256/SHA-384/SHA-512 from API level 1. The supplied evidence does not establish the deployed provider configuration or runtime policy.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The derived digest value is not used to name stored data.**
  The hexadecimal result of cacheKey.md5() is concatenated into fileName and passed to File(ctx.cacheDir, fileName) in both cache reads and writes. The derived-value-consumer analysis classifies these as persistence consumers.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Use a reviewer-authorized cache-lifecycle migration before replacing the MD5 computation: preserve the legacy MD5 semantics for legacy cache lookup where required, introduce or use a correctly named governed digest for new cache names, and explicitly choose whether legacy MD5-named cache entries are invalidated or remain readable during transition. A client-only literal substitution is not safe because it changes persisted cache-file names and digest length.

- Utils.md5 invokes java.security.MessageDigest.getInstance with the literal algorithm name "MD5" and completes a digest over this.toByteArray().
- The verified MessageDigest specification governs java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 as factory algorithm values.
- The MD5 literal at the resolved MessageDigest factory call does not satisfy the verified specification's algorithm allow-list.
- The derived hexadecimal digest contributes to names of files in the application's cache directory for both cache reads and cache writes.
- Changing the digest algorithm would change the resulting digest value and output length relative to MD5.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-007

**Strategy:** Use a reviewer-authorized cache-lifecycle migration before replacing the MD5 computation: preserve the legacy MD5 semantics for legacy cache lookup where required, introduce or use a correctly named governed digest for new cache names, and explicitly choose whether legacy MD5-named cache entries are invalidated or remain readable during transition. A client-only literal substitution is not safe because it changes persisted cache-file names and digest length.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` obtains provider implementations through `getInstance`, consumes data through `update` or `digest(byte[])`, completes through `digest`, and resets after digest completion. Its API does not define serialized or wire-level digest migration behavior.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#messagedigest-algorithms) — MD5 has a 128-bit output; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Android documents MD5, SHA-256, SHA-384, and SHA-512 as supported MessageDigest algorithms from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `SPEC java.security.MessageDigest`; its `Get` event is formed from `getInstance(algorithm)` and `getInstance(algorithm, _)`; and it constrains `algorithm` to SHA-256, SHA-384, or SHA-512 while imposing stated bounds constraints on specified overloads.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST permits SHA-2 for secure-hash applications and encourages SHA-256 at a minimum where interoperability is required.
- [official](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) — NIST transition guidance does not provide an API-level procedure for converting application-specific persisted or exchanged digest values.
