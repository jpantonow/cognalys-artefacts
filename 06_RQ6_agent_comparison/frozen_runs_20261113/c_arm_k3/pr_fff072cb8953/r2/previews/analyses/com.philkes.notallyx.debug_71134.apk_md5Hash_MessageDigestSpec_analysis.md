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
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The governed MessageDigest factory receives the literal MD5, outside the detector's accepted SHA-2 algorithm list; MD5 was also observed at the call. [C1, C2; SRC-001, RUN-001]

## Confirmed facts

- The verified MessageDigest rule governs java.security.MessageDigest and admits the three literal algorithm names SHA-256, SHA-384 and SHA-512.
- The reported factory call supplies MD5, and MD5 reached the governed call in one measured run.
- The examined use compares a temporary ZIP with the reopened exported copy as a guard against null or I/O issues.
- The repository's lexical rename assessment found no hard blocker for the three md5Hash overloads and lists their references.
- The supplied reference search for read does not contain the requested stream contract or the implementations used by md5Hash.

## Unsupported hypotheses

- The examined use is an in-process export-copy discriminator, not an established authentication mechanism.

## Missing evidence

- What guarantees do the applicable InputStream.read(byte[]) contract and actual stream implementations provide for positive-length reads?
- Does the comparison have any adversarial security significance beyond the stated export-copy and I/O check?

## Predicate assessment

### `The MessageDigest algorithm is one of SHA-256, SHA-384 or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal MD5 to java.security.MessageDigest.getInstance; MD5 was also measured at the governed call in one run.

### `Every digest() completion is preceded by at least one update on the acquired digest.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. An InputStream that returns -1 on its first read skips the update loop, but the method still calls digest().

### `Each update occurs after digest acquisition and before digest completion.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call is inside the loop between getInstance and digest(). This assesses the source-level order separately from the algorithm constraint.

### `The update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The offset argument is the literal zero.

### `Each update length is positive.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SPEC-001. The loop excludes -1 but does not explicitly exclude zero. The supplementary reference search does not provide the applicable read contract or stream implementations.

### `Each update range fits within the input buffer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SPEC-001. The length comes from InputStream.read(buffer); the supplied evidence does not establish the bounds of that return value for the streams used.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Every digest() completion is preceded by at least one update on the acquired digest.**
  An InputStream that returns -1 on its first read skips the update loop, but the method still calls digest().

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for both sides of the in-process comparison, retaining the full digest output. Rename the three weak-algorithm-named overloads and update their internal references. No stored digest migration is identified.

- The verified MessageDigest rule governs java.security.MessageDigest and admits the three literal algorithm names SHA-256, SHA-384 and SHA-512.
- The reported factory call supplies MD5, and MD5 reached the governed call in one measured run.
- The examined use compares a temporary ZIP with the reopened exported copy as a guard against null or I/O issues.
- The examined use is an in-process export-copy discriminator, not an established authentication mechanism.
- The repository's lexical rename assessment found no hard blocker for the three md5Hash overloads and lists their references.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Use SHA-256 for both sides of the in-process comparison, retaining the full digest output. Rename the three weak-algorithm-named overloads and update their internal references. No stored digest migration is identified.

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
