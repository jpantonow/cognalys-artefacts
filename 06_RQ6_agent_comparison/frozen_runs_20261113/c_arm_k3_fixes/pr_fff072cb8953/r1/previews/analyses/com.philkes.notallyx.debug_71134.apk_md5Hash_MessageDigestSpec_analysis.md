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
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

MessageDigest.getInstance receives the literal MD5, outside the reported detector's accepted algorithm list. The source and a measured run corroborate that value. [C1, C2, SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The governed call selects MD5, outside the verified specification's algorithm allow-list.
- MD5 reached the governed call in one measured application run.
- The identified export use compares a temporary ZIP with its reopened destination copy to guard against null or I/O issues.
- The lexical rename assessment found no hard blocker for the md5Hash overload family.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether any actual stream supplied to the helper returns zero for a read into its nonempty buffer.
- Whether an adversarial threat model makes collision resistance relevant to the ZIP copy comparison.

## Predicate assessment

### `The MessageDigest factory algorithm is SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal MD5 to java.security.MessageDigest.getInstance, and the runtime measurement records MD5 at that call.

### `Each no-argument digest call is preceded by at least one update on the acquired digest.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. An empty input stream makes the first read return -1, skips the update loop, and reaches digest(). This is a feasible source path, not an observed runtime trace.

### `The update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call uses offset 0.

### `The update length is positive on every update call.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The loop excludes -1 but does not explicitly exclude zero; the actual read results depend on the stream implementation and runtime input.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Each no-argument digest call is preceded by at least one update on the acquired digest.**
  An empty input stream makes the first read return -1, skips the update loop, and reaches digest(). This is a feasible source path, not an observed runtime trace.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for both locally compared digests, returning its full digest bytes. Rename the md5Hash overload family and update all references. No digest-value migration is needed because the compared values are recomputed during the same export operation.

- The governed call selects MD5, outside the verified specification's algorithm allow-list.
- MD5 reached the governed call in one measured application run.
- The identified export use compares a temporary ZIP with its reopened destination copy to guard against null or I/O issues.
- The lexical rename assessment found no hard blocker for the md5Hash overload family.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4

**Strategy:** Use SHA-256 for both locally compared digests, returning its full digest bytes. Rename the md5Hash overload family and update all references. No digest-value migration is needed because the compared values are recomputed during the same export operation.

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
