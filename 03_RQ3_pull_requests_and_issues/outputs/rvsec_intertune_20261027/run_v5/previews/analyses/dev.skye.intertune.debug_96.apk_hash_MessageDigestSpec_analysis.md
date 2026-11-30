<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hash`

**Project:** `dev.skye.intertune.debug_96.apk`  
**Class:** `com.dd3boh.outertune.widget.WidgetStore`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

WidgetStore.hash calls java.security.MessageDigest.getInstance with the literal "SHA-1", which is outside the MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512. Its immediate digest(byte[]) use is an otherwise permitted sequence; the modeled sequence is nonconforming because the acquisition constraint fails.

## Confirmed facts

- WidgetStore.hash obtains a java.security.MessageDigest with the literal algorithm name SHA-1, digests id.toByteArray(), hex-encodes the resulting bytes, and returns the first 16 characters.
- SHA-1 does not satisfy the verified MessageDigestSpec algorithm predicate, which admits only SHA-256, SHA-384, and SHA-512.
- In one measured application run, SHA-1 reached the governed call at WidgetStore.kt:581.
- The hash result is incorporated into local artwork filenames produced by artFile and lesserArtFile.
- The examined source uses the resulting artwork paths in local existence checks and artwork output selection.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether any external consumer, backup/export format, or other application relies on the current digest-derived artwork filenames.
- Whether persisted artwork from an earlier release must remain available if the filename derivation changes.
- Whether the digest-derived filename has a security-sensitive role beyond the local artwork storage behavior established in the examined source.
- What values can reach the id parameter at runtime; the source establishes its conversion to bytes but not its origin or content.

## Predicate assessment

### `The factory call that produces the digest receiver targets java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. WidgetStore imports java.security.MessageDigest and invokes MessageDigest.getInstance("SHA-1"); the specification governs that exact type.

### `The selected MessageDigest algorithm belongs to the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source literal is "SHA-1", which is outside the verified specification's literal allow-list. A runtime measurement also recorded SHA-1 reaching the governed call in one observed run.

### `The digest computation invokes digest(byte[]) after its MessageDigest factory acquisition.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The hash method directly chains MessageDigest.getInstance("SHA-1") to digest(id.toByteArray()). The specification permits digest(byte[]) after a valid Get acquisition, although the selected algorithm fails the separate allow-list predicate.

### `The complete modeled MessageDigest call sequence satisfies the specification's Get and digest(byte[]) branch requirements.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Although the source has a factory acquisition followed by digest(byte[]), the Get event requires an allow-listed algorithm. SHA-1 fails that required predicate, so the complete modeled sequence is not conforming.

### `The digest result has a security-relevant purpose such as authentication, integrity verification, password storage, signature processing, or key derivation.` — unknown (the evidence does not decide)

Evidence IDs: . The examined source establishes use in artwork file names, but does not establish an adversarial security purpose or rule out an unexamined external contract.

### `All consumers of the digest-derived filenames are internal to this application and no external consumer relies on their existing values.` — unknown (the evidence does not decide)

Evidence IDs: . The source and consumer analysis establish local file-name construction and local lookup/use sites, but the supplied scope explicitly leaves external-contract completeness unknown. It cannot establish the universal absence of backup, export, other-app, or other external consumers.

### `The hex-encoded digest value returned by hash is limited to its first 16 characters.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The hash method hex-encodes the digest bytes and applies take(16) before returning the result.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The complete modeled MessageDigest call sequence satisfies the specification's Get and digest(byte[]) branch requirements.**
  Although the source has a factory acquisition followed by digest(byte[]), the Get event requires an allow-listed algorithm. SHA-1 fails that required predicate, so the complete modeled sequence is not conforming.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for newly computed artwork filenames. Retain SHA-1 only in an explicitly named legacy-name helper used to locate existing files, and rename a legacy SHA-1-named artwork file to its SHA-256-derived name before normal lookup or output selection so existing artwork remains available. This is a review-only migration because any external filename contract remains unresolved.

- WidgetStore.hash obtains a java.security.MessageDigest with the literal algorithm name SHA-1, digests id.toByteArray(), hex-encodes the resulting bytes, and returns the first 16 characters.
- SHA-1 does not satisfy the verified MessageDigestSpec algorithm predicate, which admits only SHA-256, SHA-384, and SHA-512.
- The hash result is incorporated into local artwork filenames produced by artFile and lesserArtFile.
- The examined source uses the resulting artwork paths in local existence checks and artwork output selection.
- The supplied evidence does not establish whether an external, backup, export, or cross-release contract relies on the existing digest-derived filenames.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-004, C-005, C-007

**Strategy:** Use SHA-256 for newly computed artwork filenames. Retain SHA-1 only in an explicitly named legacy-name helper used to locate existing files, and rename a legacy SHA-1-named artwork file to its SHA-256-derived name before normal lookup or output selection so existing artwork remains available. This is a review-only migration because any external filename contract remains unresolved.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest computes digests; getInstance selects an algorithm/provider; update and digest implement the documented digest lifecycle; digest(byte[]) performs final update plus completion; and current Java SE documentation specifies platform-support information.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 are standard MessageDigest names; standard names are case-insensitive; the listed digest lengths differ; and additional provider aliases are provider-specific.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST states that federal agencies should transition from SHA-1 to SHA-2 or SHA-3 and identifies a planned SHA-1 transition completion date of December 31, 2030.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is declared for `java.security.MessageDigest`, models the stated getInstance/update/digest signatures and ordering, and contains the literal condition `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
