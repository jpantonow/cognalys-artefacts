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

`General.sha1` passes the literal `"SHA-1"` to `java.security.MessageDigest.getInstance`; SHA-1 is outside the MessageDigestSpec allow-list for the reported algorithm constraint. [C-001, C-002]

## Confirmed facts

- General.sha1 imports java.security.MessageDigest, acquires an instance with the literal "SHA-1", digests its ByteArray parameter, and returns the digest as hexadecimal text.
- The literal SHA-1 used by General.sha1 does not satisfy the verified MessageDigestSpec algorithm allow-list.
- The runtime measurement recorded SHA-1 reaching the governed call at General.kt:536 in 68 reported application runs.
- A resolved caller uses General.sha1(user.username.getBytes()) as part of the filename passed to RawObjectDB for subreddit storage.
- The established digest usage is a persisted identifier used in a database filename, rather than an in-process-only recomputed discriminator.

## Unsupported hypotheses

None reported.

## Missing evidence

- How are existing SHA-1-derived subreddit database files handled when the application is upgraded or when a filename derivation changes?
- Does any packaged, external, backup/restore, or cross-release consumer depend on the current database filename format?
- Which Android/runtime versions and security providers are deployed, and which governed algorithm names they support?
- Does the persisted identifier serve a security-sensitive role not visible in the supplied source and consumer evidence?

## Predicate assessment

### `The MessageDigest algorithm argument used by General.sha1 belongs to the MessageDigestSpec allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. General.sha1 explicitly calls the imported java.security.MessageDigest.getInstance with the literal "SHA-1". SHA-1 is not one of the three allowed algorithm literals in the verified specification.

### `A MessageDigest acquisition occurs before the digest(byte[]) completion performed by General.sha1.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method obtains a MessageDigest into digest before returning toHex(digest.digest(plaintext)). This is the specification's permitted Get followed by digest(byte[]) branch.

### `The digest(byte[]) completion in General.sha1 is invoked on the MessageDigest instance acquired in that method.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The local variable digest is declared as MessageDigest, assigned from MessageDigest.getInstance("SHA-1"), and is the receiver of digest.digest(plaintext).

### `The derived value returned by General.sha1 has no persistence sink.` — violated (the requirement does not hold)

Evidence IDs: SRC-002, FLOW-001, CALL-001. The resolved caller incorporates General.sha1(user.username.getBytes()) into a database filename. The derived-value consumer analysis classifies this as persistence.

### `The persisted filename contract remains compatible across releases if the digest derivation changes.` — unknown (the evidence does not decide)

Evidence IDs: SRC-002, FLOW-001. The supplied evidence establishes that the value participates in a persisted database filename, but it does not establish existing-file migration, invalidation, backward-read behavior, or cross-release compatibility.

### `The digest use serves a security-sensitive purpose.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, FLOW-001. The examined evidence establishes a persisted database-filename use, but does not establish authentication, integrity verification, password handling, signature processing, or another security-sensitive purpose.

### `A governed replacement algorithm is available from the configured deployment runtime and provider.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001. No deployed Android/runtime version or configured security-provider evidence was supplied. The source and the observed runtime measurement establish SHA-1 at this call, not availability of a replacement in the deployment environment.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The derived value returned by General.sha1 has no persistence sink.**
  The resolved caller incorporates General.sha1(user.username.getBytes()) into a database filename. The derived-value consumer analysis classifies this as persistence.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not replace the current derivation until the persisted database-filename lifecycle establishes an authorized backward-compatibility outcome (for example, discovery and migration of legacy files or deliberate invalidation). Any later change must preserve the policy's method-naming constraint and the persisted-value contract rather than merely substituting SHA-256 in `sha1`.

- General.sha1 imports java.security.MessageDigest, acquires an instance with the literal "SHA-1", digests its ByteArray parameter, and returns the digest as hexadecimal text.
- The literal SHA-1 used by General.sha1 does not satisfy the verified MessageDigestSpec algorithm allow-list.
- A resolved caller uses General.sha1(user.username.getBytes()) as part of the filename passed to RawObjectDB for subreddit storage.
- The established digest usage is a persisted identifier used in a database filename, rather than an in-process-only recomputed discriminator.
- The supplied evidence does not determine whether the persisted filename scheme has an external, packaged, or cross-release compatibility contract.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-004, C-005, C-006

**Strategy:** Do not replace the current derivation until the persisted database-filename lifecycle establishes an authorized backward-compatibility outcome (for example, discovery and migration of legacy files or deliberate invalidation). Any later change must preserve the policy's method-naming constraint and the persisted-value contract rather than merely substituting SHA-256 in `sha1`.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — Documents MessageDigest API semantics and supported-algorithm information used above.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — Documents SHA-1/SHA-2 names, output lengths, and responsibility for algorithm suitability.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the modeled method forms, order clause, and constraint predicates.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — States that federal agencies should transition away from SHA-1 and use SHA-2 or SHA-3; encourages SHA-256 at minimum for hash-function interoperability.
- [official](https://docs.oracle.com/javase/7/docs/api/java/security/MessageDigest.html) — Java SE 7 lists SHA-256 in required support while the Java SE 6 page does not list it in the required MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/6/docs/api/java/security/MessageDigest.html) — Provides the Java SE 6 MessageDigest required-algorithm documentation used in the compatibility comparison.
