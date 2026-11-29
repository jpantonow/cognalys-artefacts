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

MessageDigest.getInstance receives the literal MD5, outside the detector’s accepted algorithm list. The governed acquisition was also observed with MD5. [C1, C2; SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The target imports java.security.MessageDigest and acquires it with the literal MD5.
- The application reached the governed call with MD5 in one measured run.
- The examined export code uses the two hashes to check the copied ZIP after reopening the destination; its comment describes guarding against null and I/O issues.
- The direct repository references found for the three md5Hash overloads are in IOExtensions.kt and ExportExtensions.kt.

## Unsupported hypotheses

None reported.

## Missing evidence

- What does the applicable InputStream.read(byte[]) contract guarantee for a nonempty buffer, and do the streams reaching this helper conform to it?
- The measured run establishes acquisition with MD5 but does not establish the complete runtime update/digest trace or a security impact.

## Predicate assessment

### `The MessageDigest acquisition uses an algorithm in the specification's allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal MD5, which is outside the verified allow-list; MD5 was also measured at the governed call in one run.

### `Each no-argument digest call follows at least one update on the acquired MessageDigest.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SRC-002, SPEC-001. An empty input stream can return -1 on the first read, bypassing the update loop before digest() is called. The public stream helper accepts such an input, and the export caller also hashes a reopened destination.

### `The update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call passes offset 0.

### `Every update length is positive.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SPEC-001. The loop excludes -1 but does not explicitly exclude zero. The supplied reference search does not provide the requested InputStream.read contract or establish the behavior of the streams used.

### `Every update length fits within the input buffer from the supplied offset.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SPEC-001. The length comes from InputStream.read(buffer), but the supplied evidence does not include its contract or the relevant stream implementations.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Each no-argument digest call follows at least one update on the acquired MessageDigest.**
  An empty input stream can return -1 on the first read, bypassing the update loop before digest() is called. The public stream helper accepts such an input, and the export caller also hashes a reopened destination.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for both in-process comparisons, retain the full digest output, and rename the overload family and its repository references consistently. Digest bytes and length change, but the examined comparison does not persist or export them.

- The target imports java.security.MessageDigest and acquires it with the literal MD5.
- The application reached the governed call with MD5 in one measured run.
- The examined export code uses the two hashes to check the copied ZIP after reopening the destination; its comment describes guarding against null and I/O issues.
- The direct repository references found for the three md5Hash overloads are in IOExtensions.kt and ExportExtensions.kt.
- The supplied evidence does not establish an adversarial security impact from the digest comparison.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Use SHA-256 for both in-process comparisons, retain the full digest output, and rename the overload family and its repository references consistently. Digest bytes and length change, but the examined comparison does not persist or export them.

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
