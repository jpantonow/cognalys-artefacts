<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5Hash`

**Project:** `com.philkes.notallyx.debug_71134.apk`  
**Class:** `com.philkes.notallyx.utils.IOExtensionsKt`  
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
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The governed MessageDigest factory receives the literal MD5, outside the reported algorithm allow-list; a runtime observation also recorded MD5. [C1, C2]

## Confirmed facts

- The reviewed helper requests MD5, outside the verified MessageDigest rule's literal algorithm allow-list.
- A runtime measurement observed MD5 at the governed call in one exploration run.
- The identified digest comparison checks a copied ZIP against its temporary source during export; the source describes the check as guarding against null or I/O issues when reopening the destination.
- The repository rename assessment found no hard blocker for the three md5Hash overloads in its lexical scope.

## Unsupported hypotheses

None reported.

## Missing evidence

- What read-result bounds apply to every InputStream implementation that can reach the helper, including streams opened by the content resolver?
- Does any external or otherwise unexamined consumer depend on the public helper's MD5 output? The bounded consumer trace did not identify one.
- The evidence does not establish an adversarial security impact from the export comparison.

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384 or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal MD5, and a runtime measurement recorded MD5 at the governed call.

### `Each zero-argument digest call follows at least one update on the acquired digest.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. If the initial read returns end-of-stream, the loop is skipped and digest() is called without an update. The helper accepts an InputStream and does not reject empty input.

### `The update offset is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call passes the literal zero as its offset.

### `Every update length is positive.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The loop excludes -1 but does not itself exclude zero. The supplied supplementary runtime observation does not establish the read contract or all possible read results.

### `Every update range fits within the input buffer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The length comes from InputStream.read(buffer); the supplied evidence does not establish the applicable read-result bounds for every input stream accepted by the helper.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Each zero-argument digest call follows at least one update on the acquired digest.**
  If the initial read returns end-of-stream, the loop is skipped and digest() is called without an update. The helper accepts an InputStream and does not reject empty input.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for both sides of the in-process comparison, retaining the full digest output and existing derivation shape. Rename the overload family and update its callers together. No stored-value migration is needed.

- The reviewed helper requests MD5, outside the verified MessageDigest rule's literal algorithm allow-list.
- A runtime measurement observed MD5 at the governed call in one exploration run.
- The identified digest comparison checks a copied ZIP against its temporary source during export; the source describes the check as guarding against null or I/O issues when reopening the destination.
- The repository rename assessment found no hard blocker for the three md5Hash overloads in its lexical scope.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C5

**Strategy:** Use SHA-256 for both sides of the in-process comparison, retaining the full digest output and existing derivation shape. Rename the overload family and update its callers together. No stored-value migration is needed.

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
