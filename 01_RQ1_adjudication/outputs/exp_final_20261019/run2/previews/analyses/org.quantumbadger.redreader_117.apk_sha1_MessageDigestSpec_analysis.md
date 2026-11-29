<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `sha1`

**Project:** `org.quantumbadger.redreader_117.apk`  
**Class:** `org.quantumbadger.redreader.common.General`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The resolved java.security.MessageDigest.getInstance call in General.sha1 is passed the literal "SHA-1", violating the MessageDigest rule's required algorithm-membership constraint (CLM-001, CLM-002).

## Confirmed facts

- General.sha1 acquires a java.security.MessageDigest using the literal "SHA-1", digests its ByteArray parameter, and returns an uppercase hexadecimal representation of the digest bytes.
- The SHA-1 factory acquisition in General.sha1 does not satisfy the verified MessageDigest specification's algorithm-membership requirement.
- The only resolved caller supplied for General.sha1 derives a RawObjectDB filename from the digest of a Reddit username.
- The digest result functions as a persisted identifier in the examined flow, rather than solely as an in-process recomputed discriminator.
- A client-only algorithm change is not safe under the conditional internal-recomputed-digest classification because the examined consumer persists the derived value in a database filename.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether persisted database filenames containing SHA-1-derived username text must remain compatible with earlier releases, restored data, or consumers outside the examined repository.
- Whether the persisted identifier is a cache-only name whose prior values may be discarded, or a retained database identity requiring migration or compatibility handling.
- Whether the digest has any security function beyond its established persisted-identifier use.
- Which security provider and Android/Java runtime execute this code, and whether a candidate governed algorithm is available there.
- Whether the detector used the same CrySL specification revision as the retrieved verified specification.

## Predicate assessment

### `The factory acquisition in General.sha1 targets java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. General.kt imports java.security.MessageDigest, declares the local digest variable as MessageDigest, and assigns it from MessageDigest.getInstance("SHA-1").

### `The selected algorithm at the governed MessageDigest factory acquisition belongs to the specification allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal "SHA-1" to MessageDigest.getInstance, while the verified MessageDigest specification admits SHA-256, SHA-384, and SHA-512. Runtime measurement also recorded SHA-1 reaching this governed location.

### `The digest computation in General.sha1 occurs after its MessageDigest acquisition.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Within General.sha1, the local MessageDigest is acquired before digest.digest(plaintext) is invoked. The digest(byte[]) branch is permitted after Get by the specification.

### `A digest eligible for the conditional client-only change classification is not used to name stored data.` — violated (the requirement does not hold)

Evidence IDs: SRC-002, FLOW-001. The returned hexadecimal digest is concatenated into a filename ending in "_subreddits.db" and supplied when constructing RawObjectDB. The derived-consumer analysis classifies this as persistence.

### `A security-purpose classification is established before asserting a security impact for this digest.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied source and consumer analysis establish use in a persisted database filename, but do not establish authentication, integrity verification, password handling, or another security purpose.

### `The deployed runtime provider supports any candidate governed replacement algorithm.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied evidence does not identify the deployed Android/Java runtime or its selected security provider. General.sha1 catches acquisition exceptions, but that does not establish provider support for another algorithm.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **A digest eligible for the conditional client-only change classification is not used to name stored data.**
  The returned hexadecimal digest is concatenated into a filename ending in "_subreddits.db" and supplied when constructing RawObjectDB. The derived-consumer analysis classifies this as persistence.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use a review-only multi-file migration rather than replacing the SHA-1 literal in place: the digest contributes to a persisted RawObjectDB filename. The patch must preserve access to existing SHA-1-derived filenames through legacy lookup or migration, unless a reviewer explicitly approves discard semantics; callers may then move to a correctly named governed-digest path or the method may be renamed under rename-safety while preserving the signature, return type, and value-derivation constraints.

- The SHA-1 factory acquisition in General.sha1 does not satisfy the verified MessageDigest specification's algorithm-membership requirement.
- The only resolved caller supplied for General.sha1 derives a RawObjectDB filename from the digest of a Reddit username.
- The digest result functions as a persisted identifier in the examined flow, rather than solely as an in-process recomputed discriminator.
- A client-only algorithm change is not safe under the conditional internal-recomputed-digest classification because the examined consumer persists the derived value in a database filename.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-002, CLM-003, CLM-004, CLM-006

**Strategy:** Use a review-only multi-file migration rather than replacing the SHA-1 literal in place: the digest contributes to a persisted RawObjectDB filename. The patch must preserve access to existing SHA-1-derived filenames through legacy lookup or migration, unless a reviewer explicitly approves discard semantics; callers may then move to a correctly named governed-digest path or the method may be renamed under rename-safety while preserving the signature, return type, and value-derivation constraints.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update then completes; completion resets the object; `getInstance` selects an implementation through providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents standard SHA algorithm names, case-insensitive naming, output sizes, and Java SE required-algorithm information.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle provider documentation lists SHA-256, SHA-384, and SHA-512 among MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Supports the distinction between Java SE requirements and individual provider support on older platforms.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs federal agencies to transition away from SHA-1 and use SHA-2 or SHA-3 alternatives, and encourages at least SHA-256 where hash interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`, `update`, and `digest` event patterns, the event protocol, and the SHA-256/SHA-384/SHA-512 membership condition.
- [official](https://csrc.nist.gov/files/pubs/fips/180-4/final/docs/fips180-4.pdf) — FIPS PUB 180-4 section 6.1 specifies SHA-1 and its 160-bit message digest.
- [official](https://doi.org/10.6028/NIST.FIPS.180-4) — NIST publishes FIPS PUB 180-4 as the Secure Hash Standard.
