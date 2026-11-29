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

MessageDigest.getInstance is called with MD5, outside the detector's accepted algorithm list; MD5 was also observed at that call. [C1, C2; SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The reported call is java.security.MessageDigest.getInstance with the literal MD5.
- MD5 reached the governed call in one observed application run.
- The export comparison is intended to guard against null or I/O problems when reopening the destination URI.
- The repository's lexical rename assessment lists three md5Hash declarations and no hard blockers.

## Unsupported hypotheses

- The observed digest use is an in-process export-copy discriminator; the evidence does not establish a security impact.

## Missing evidence

- Do the applicable InputStream contract and actual stream implementations guarantee a positive read count no greater than the buffer size whenever the read is not -1?
- Is adversarial modification of the export destination within the application's threat model?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384 or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The governed factory call uses the literal MD5, which is outside the verified rule's allow-list. MD5 was also measured at the call in one application run.

### `Every no-argument digest call is preceded by at least one update after acquisition.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SRC-002, SPEC-001. An input stream can be empty: if the first read returns -1, the loop is skipped and digest() is called without an update. The URI-side export check can encounter an empty destination.

### `Each update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call uses the literal offset 0.

### `Each update length is positive.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The loop rejects -1 but does not itself reject 0. The supplied read references do not establish the return-value contract or behavior of the actual stream implementations.

### `Each update range fits within the input buffer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The length comes from InputStream.read(buffer), but the supplied evidence does not document that call's return-value contract or the actual stream implementations.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Every no-argument digest call is preceded by at least one update after acquisition.**
  An input stream can be empty: if the first read returns -1, the loop is skipped and digest() is called without an update. The URI-side export check can encounter an empty destination.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for both values computed during the same export operation. Rename the three overloads and update all references, preserving their signatures and full-digest return shape. The digest length changes, but no persisted or external digest consumer was identified in the complete reachable scope. No value migration is needed.

- The reported call is java.security.MessageDigest.getInstance with the literal MD5.
- MD5 reached the governed call in one observed application run.
- The export comparison is intended to guard against null or I/O problems when reopening the destination URI.
- The observed digest use is an in-process export-copy discriminator; the evidence does not establish a security impact.
- The repository's lexical rename assessment lists three md5Hash declarations and no hard blockers.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Use SHA-256 for both values computed during the same export operation. Rename the three overloads and update all references, preserving their signatures and full-digest return shape. The digest length changes, but no persisted or external digest consumer was identified in the complete reachable scope. No value migration is needed.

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
