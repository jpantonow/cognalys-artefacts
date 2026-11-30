<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `sha1`

**Project:** `org.quantumbadger.redreader_117.apk`  
**Class:** `org.quantumbadger.redreader.common.General`  
**Specification:** `MessageDigestSpec`  
**Decision:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`  
**Review status:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`

## Interpretation

The digest participates in an external contract. A client-only algorithm replacement is not compatible with the supplied evidence.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

General.sha1 calls java.security.MessageDigest.getInstance with the literal "SHA-1", which is outside the MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512 (C-001, C-002).

## Confirmed facts

- General.sha1 imports java.security.MessageDigest, obtains an instance with the literal algorithm argument "SHA-1", digests its ByteArray parameter, hex-encodes the digest bytes, and returns the resulting String.
- MessageDigestSpec governs java.security.MessageDigest and its factory-algorithm predicate admits SHA-256, SHA-384, and SHA-512.
- The resolved repository caller of General.sha1 passes user.username.getBytes() and incorporates the returned value into a "_subreddits.db" filename.
- The reviewed derived-value-consumer analysis classifies the General.sha1 result as persisted and does not identify a transmission consumer within its bounded analysis.
- The supplied evidence establishes persisted-identifier use of the digest but does not establish a security purpose or a compatible migration contract for existing persisted filenames.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether existing persisted database files named with SHA-1-derived values must remain discoverable after an application upgrade.
- Whether any prior release, backup/restore mechanism, unexamined packaged code, or external component consumes the existing database filename convention.
- Whether the relevant execution path is reached in production and whether SHA-1 is supported by the deployed Android provider configuration.
- Whether the persisted identifier has any security-relevant role beyond the source-level filename use shown.

## Predicate assessment

### `The factory algorithm argument in General.sha1 belongs to the MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. General.sha1 resolves MessageDigest to java.security.MessageDigest, calls getInstance with the literal "SHA-1", and the verified specification admits only SHA-256, SHA-384, and SHA-512.

### `The General.sha1 computation follows the modeled Get-then-digest(byte[]) branch for its MessageDigest receiver.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. General.sha1 obtains a MessageDigest instance and invokes digest(plaintext) on the declared MessageDigest variable. The specification permits digest(byte[]) after Get without a separate update call.

### `The value returned by General.sha1 is not used to name persisted data.` — violated (the requirement does not hold)

Evidence IDs: SRC-002, FLOW-001, CALL-001. The resolved caller concatenates General.sha1(user.username.getBytes()) into a filename ending in "_subreddits.db", which is passed to RawObjectDB; the derived consumer analysis classifies this as persistence.

### `The deployed runtime provides an implementation for the SHA-1 algorithm requested by General.sha1.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source requests SHA-1 and catches a factory exception, but the supplied evidence does not establish the deployed Android runtime or configured provider support.

### `The persisted filename derived from General.sha1 has no compatibility requirement with data created by an earlier release or another producer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-002, FLOW-001. The evidence establishes that the digest contributes to a database filename, but supplies no cache-format, upgrade, or cross-release contract that would decide whether existing names must remain stable.

### `The digest returned by General.sha1 is used for a security function such as authentication, integrity verification, password storage, signature processing, or key derivation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-002, FLOW-001, SPEC-001. The enumerated resolved caller uses the value in a persisted database filename. The supplied source does not establish any of the stated security purposes.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The value returned by General.sha1 is not used to name persisted data.**
  The resolved caller concatenates General.sha1(user.username.getBytes()) into a filename ending in "_subreddits.db", which is passed to RawObjectDB; the derived consumer analysis classifies this as persistence.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not replace or redirect the SHA-1-derived filename until the persisted RawObjectDB filename compatibility contract is resolved. Any eventual migration must preserve discovery of existing SHA-1-named data or explicitly establish its permitted invalidation/cleanup behavior before moving callers to a correctly named governed digest routine.

- General.sha1 imports java.security.MessageDigest, obtains an instance with the literal algorithm argument "SHA-1", digests its ByteArray parameter, hex-encodes the digest bytes, and returns the resulting String.
- MessageDigestSpec governs java.security.MessageDigest and its factory-algorithm predicate admits SHA-256, SHA-384, and SHA-512.
- The resolved repository caller of General.sha1 passes user.username.getBytes() and incorporates the returned value into a "_subreddits.db" filename.
- The reviewed derived-value-consumer analysis classifies the General.sha1 result as persisted and does not identify a transmission consumer within its bounded analysis.
- The supplied evidence establishes persisted-identifier use of the digest but does not establish a security purpose or a compatible migration contract for existing persisted filenames.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-004, C-005

**Strategy:** Do not replace or redirect the SHA-1-derived filename until the persisted RawObjectDB filename compatibility contract is resolved. Any eventual migration must preserve discovery of existing SHA-1-named data or explicitly establish its permitted invalidation/cleanup behavior before moving callers to a correctly named governed digest routine.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — Documents the `MessageDigest` API semantics and Java SE 26 support statements summarized above.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — Lists SHA-1, SHA-256, SHA-384, and SHA-512 standard names and their distinct digest lengths; standard names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/26/security/security-developer-guide.pdf) — Uses SHA-256 in Oracle's message-digest example.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — States federal agencies should transition away from SHA-1 as soon as possible and use SHA-2 or SHA-3 alternatives.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Scopes the rule to `java.security.MessageDigest`; contains the verbatim `getInstance` clauses and the literal SHA-256/SHA-384/SHA-512 predicate.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 documents SHA-256 as mandatory support but does not list SHA-384 or SHA-512 as mandatory.
- [official](https://docs.oracle.com/javase/7/docs/api/java/security/MessageDigest.html) — Java SE 7 documents SHA-256 as mandatory support but does not list SHA-384 or SHA-512 as mandatory.
- [official](https://docs.oracle.com/javase/6/docs/api/java/security/MessageDigest.html) — Java SE 6 `MessageDigest` documentation does not provide the later mandatory-algorithm list.
