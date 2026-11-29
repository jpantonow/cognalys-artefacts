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

The reported MessageDigest.getInstance call passes MD5, outside the detector's accepted SHA-2 algorithms; MD5 was also observed at that call in a measured run (C1, C2; SRC-001, SPEC-001, RUN-001).

## Confirmed facts

- The reported factory call uses MD5, and MD5 violates the verified MessageDigest algorithm constraint.
- MD5 reached the governed call in one measured application run.
- The export code compares a freshly computed temporary-ZIP digest with a freshly computed digest of the reopened destination.
- The repository's lexical rename assessment found no hard blocker for the md5Hash overload family.

## Unsupported hypotheses

None reported.

## Missing evidence

- What return-value guarantees apply to the relevant InputStream.read(byte[]) implementations, particularly the content-resolver stream?
- Did an empty-stream or zero-length-update path occur in an application run? RUN-001 measures the factory argument, not the full call sequence.
- The supplied evidence does not establish an adversarial security impact from the comparison.

## Predicate assessment

### `The MessageDigest factory algorithm is SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal MD5 to java.security.MessageDigest.getInstance; MD5 is outside the verified rule's allow-list.

### `Each update and digest call uses the MessageDigest instance acquired by the method.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. Both calls use the local digest returned by the factory.

### `Every no-argument digest call is preceded by at least one update on that instance.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. An input stream already at end of stream bypasses the update loop and reaches digest(). The method does not reject empty input.

### `The offset passed to update is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call passes the literal zero.

### `The length passed to every update is positive.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The loop tests only for -1; the supplied evidence does not establish the applicable read contract or the possible return values of all relevant stream implementations. The supplementary entry lists read references rather than that contract.

### `The buffer is at least as long as the update offset plus its length.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The length comes from InputStream.read(buffer), but the supplied evidence does not establish its return-value contract or the behavior of the relevant stream implementations.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Every no-argument digest call is preceded by at least one update on that instance.**
  An input stream already at end of stream bypasses the update loop and reaches digest(). The method does not reject empty input.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for both freshly computed comparison values. Return the full digest, preserve the overload signatures and return types, and rename the overloads and their references together. The exported ZIP format does not change and no digest migration is needed in the examined scope.

- The reported factory call uses MD5, and MD5 violates the verified MessageDigest algorithm constraint.
- MD5 reached the governed call in one measured application run.
- The export code compares a freshly computed temporary-ZIP digest with a freshly computed digest of the reopened destination.
- The repository's lexical rename assessment found no hard blocker for the md5Hash overload family.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4

**Strategy:** Use SHA-256 for both freshly computed comparison values. Return the full digest, preserve the overload signatures and return types, and rename the overloads and their references together. The exported ZIP format does not change and no digest migration is needed in the examined scope.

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
