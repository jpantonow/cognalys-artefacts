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
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The governed java.security.MessageDigest factory call in General.sha1 selects the literal algorithm "SHA-1", which is outside the MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512 (CLM-001, CLM-002). Runtime observations also reached that SHA-1 call (CLM-003).

## Confirmed facts

- General.sha1 obtains a java.security.MessageDigest using the literal algorithm name "SHA-1" and returns the uppercase hexadecimal encoding of digesting its ByteArray parameter.
- The MessageDigest specification governs java.security.MessageDigest and requires the factory algorithm to be SHA-256, SHA-384, or SHA-512.
- SHA-1 reached the governed source location during each of the 68 reported runtime observations.
- The resolved caller uses the SHA-1 digest of a Reddit username as part of a subreddits database filename.
- The filename constructed by RedditSubredditManager is passed to a RawObjectDB instance that subclasses SQLiteOpenHelper.

## Unsupported hypotheses

- The identified use is a persisted identifier rather than an established security digest use.

## Missing evidence

- Whether existing installations contain databases named with the SHA-1-derived filename.
- Whether database-name compatibility extends to backups, exports, other applications, documentation, or historical releases.
- Whether SQLite journal, WAL, or shared-memory sidecar files exist for any prior database using the SHA-1-derived filename.
- Whether the username-derived filename has an external compatibility dependency not represented in the supplied repository evidence.
- Whether the deployed Android runtime and provider support the governed replacement algorithms; the supplied build evidence does not state a minimum SDK.

## Predicate assessment

### `The selected algorithm at each governed java.security.MessageDigest factory call is a member of the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. General.sha1 declares a MessageDigest, acquires it through MessageDigest.getInstance("SHA-1"), and the specification allow-list excludes SHA-1. Runtime measurement also recorded SHA-1 reaching the governed location.

### `The MessageDigest computation in General.sha1 follows a permitted acquisition-then-digest(byte[]) sequence.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method acquires a typed MessageDigest instance before calling digest.digest(plaintext). The specification permits digest(byte[]) after Get without an explicit update.

### `The digest use serves a security-sensitive purpose.` — unknown (the evidence does not decide)

Evidence IDs: SRC-002, SUP-001, FLOW-001. The resolved usage constructs a SQLite database filename from the digest of a username. The supplied evidence does not establish authentication, integrity verification, password storage, or another security-sensitive purpose.

### `All consumers of the digest-derived database filename are internal to this application and have no external or cross-release compatibility dependency.` — unknown (the evidence does not decide)

Evidence IDs: SRC-002, SUP-001, FLOW-001. The examined code establishes an internal SQLite database-name use, but the supplied scope does not establish the absence of backup, export, other-application, historical-release, or other external consumers.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use a new SHA-256-derived filename for future subreddit databases. Preserve General.sha1 as an explicitly legacy derivation only for locating the prior SHA-1 filename during migration; do not make that weak-algorithm-named function compute SHA-256. Before constructing or opening RawObjectDB under the SHA-256 filename, if the new database does not exist and the legacy database does, rename the legacy database and its SQLite -journal, -wal, and -shm companions to the new names. This preserves existing local data while changing new names to a governed algorithm.

- General.sha1 obtains a java.security.MessageDigest using the literal algorithm name "SHA-1" and returns the uppercase hexadecimal encoding of digesting its ByteArray parameter.
- The MessageDigest specification governs java.security.MessageDigest and requires the factory algorithm to be SHA-256, SHA-384, or SHA-512.
- SHA-1 reached the governed source location during each of the 68 reported runtime observations.
- The resolved caller uses the SHA-1 digest of a Reddit username as part of a subreddits database filename.
- The filename constructed by RedditSubredditManager is passed to a RawObjectDB instance that subclasses SQLiteOpenHelper.
- The identified use is a persisted identifier rather than an established security digest use.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Use a new SHA-256-derived filename for future subreddit databases. Preserve General.sha1 as an explicitly legacy derivation only for locating the prior SHA-1 filename during migration; do not make that weak-algorithm-named function compute SHA-256. Before constructing or opening RawObjectDB under the SHA-256 filename, if the new database does not exist and the legacy database does, rename the legacy database and its SQLite -journal, -wal, and -shm companions to the new names. This preserves existing local data while changing new names to a governed algorithm.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update then completes; completion resets the object; `getInstance` selects an implementation through providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents standard SHA algorithm names, case-insensitive naming, output sizes, and Java SE required-algorithm information.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle provider documentation lists SHA-256, SHA-384, and SHA-512 among MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Supports the distinction between Java SE requirements and individual provider support on older platforms.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs federal agencies to transition away from SHA-1 and use SHA-2 or SHA-3 alternatives, and encourages at least SHA-256 where hash interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`, `update`, and `digest` event patterns, the event protocol, and the SHA-256/SHA-384/SHA-512 membership condition.
- [official](https://csrc.nist.gov/files/pubs/fips/180-4/final/docs/fips180-4.pdf) — FIPS PUB 180-4 section 6.1 specifies SHA-1 and its 160-bit message digest.
- [official](https://doi.org/10.6028/NIST.FIPS.180-4) — NIST publishes FIPS PUB 180-4 as the Secure Hash Standard.
