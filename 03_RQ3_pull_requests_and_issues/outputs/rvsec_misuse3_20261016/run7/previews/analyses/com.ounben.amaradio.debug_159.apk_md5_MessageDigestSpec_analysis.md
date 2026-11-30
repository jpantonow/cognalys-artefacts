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

Utils.md5 passes the literal "MD5" to java.security.MessageDigest.getInstance, which is outside the rule's accepted SHA-256, SHA-384, and SHA-512 algorithm set.

## Confirmed facts

- Utils.md5 creates a java.security.MessageDigest for MD5, digests the receiver string's byte representation, and returns lowercase hexadecimal output.
- MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512.
- The MD5 algorithm literal in Utils.md5 fails the verified MessageDigestSpec algorithm-membership requirement.
- The source-level call sequence uses the permitted Get followed by digest(byte[]) branch.
- The md5 result is used as an application cache-file name for both cache reads and cache writes.
- The examined derived-value analysis classifies the digest value as non-persisted and non-transmitted and identifies cache-file consumers.
- The runtime measurement recorded MD5 as the value reaching the governed call in two runs.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether cache files named with the current MD5 output need cross-release compatibility or may be treated as disposable cache entries.
- Whether any external or otherwise unexamined consumer depends on the exact digest-derived file-name format.
- Whether the selected runtime/provider configuration supports a candidate governed algorithm; provider availability is not established by the supplied source.

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed method invokes MessageDigest.getInstance with the literal "MD5", which is outside the verified specification allow-list.

### `A MessageDigest acquisition occurs before the digest(byte[]) computation branch.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The chained expression obtains a MessageDigest instance with getInstance("MD5") and invokes digest(this.toByteArray()) on that instance. The verified protocol permits digest(byte[]) after Get without a separate update call.

### `The digest computation uses the String receiver's byte representation as its input.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The md5 extension method passes this.toByteArray() to digest(byte[]).

### `The digest use has a cache-file-key role.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, FLOW-001. Both resolved callers prepend "cache_" to cacheKey.md5() and use the result as a File name under ctx.cacheDir: one reads a cache file and the other writes one.

### `A security-sensitive role for the digest is established.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, FLOW-001, SPEC-001. The supplied source establishes cache-file naming, but does not establish authentication, adversarial integrity verification, password storage, signatures, key derivation, or another security-sensitive role.

### `The cache-key digest value has no compatibility obligation to values from an earlier application release.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, FLOW-001. The source shows that the value names cache-directory files, but does not state whether cache files produced by an earlier release must remain readable after an algorithm change.

## Migration assessment

**Usage kind:** `cache`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the MD5 literal with detector-accepted SHA-256 while preserving the helper's signature, return type, and lowercase-hex derivation shape. Rename the helper to accurately identify SHA-256 and update its resolved callers, as rename_safety permits. Same-version cache reads and writes will continue to derive matching names; publication requires review of whether MD5-named cache artifacts from earlier releases may be discarded.

- Utils.md5 creates a java.security.MessageDigest for MD5, digests the receiver string's byte representation, and returns lowercase hexadecimal output.
- MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512.
- The MD5 algorithm literal in Utils.md5 fails the verified MessageDigestSpec algorithm-membership requirement.
- The md5 result is used as an application cache-file name for both cache reads and cache writes.
- The examined derived-value analysis classifies the digest value as non-persisted and non-transmitted and identifies cache-file consumers.
- The runtime measurement recorded MD5 as the value reaching the governed call in two runs.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-006, CLM-008

**Strategy:** Replace the MD5 literal with detector-accepted SHA-256 while preserving the helper's signature, return type, and lowercase-hex derivation shape. Rename the helper to accurately identify SHA-256 and update its resolved callers, as rename_safety permits. Same-version cache reads and writes will continue to derive matching names; publication requires review of whether MD5-named cache artifacts from earlier releases may be discarded.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Official Java API documentation for `java.security.MessageDigest`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Oracle Java Security Standard Algorithm Names specification.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Official Java SE 8 `MessageDigest` API documentation.
- [official](https://docs.oracle.com/en/java/javase/27/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle Java Cryptography Architecture Reference Guide.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle Providers documentation.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — CROSSINGTUD Crypto-API-Rules `MessageDigest.crysl` source.
