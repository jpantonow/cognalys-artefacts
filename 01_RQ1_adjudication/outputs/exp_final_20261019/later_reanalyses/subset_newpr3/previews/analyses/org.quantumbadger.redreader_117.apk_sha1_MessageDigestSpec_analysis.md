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

General.sha1 calls java.security.MessageDigest.getInstance("SHA-1"). SHA-1 is outside MessageDigestSpec's SHA-256/SHA-384/SHA-512 allow-list; the subsequent digest(byte[]) sequence is permitted and is not the cause of this finding.

## Confirmed facts

- General.sha1 requests SHA-1 from java.security.MessageDigest, digests its ByteArray parameter, and returns the digest as uppercase hexadecimal text.
- SHA-1 is outside the MessageDigestSpec algorithm allow-list of SHA-256, SHA-384, and SHA-512.
- In 68 recorded application runs, SHA-1 reached the governed call at General.kt:536.
- The reviewed SHA-1 digest value is used as part of a persisted SQLite database filename for subreddit data.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether users possess databases created by earlier releases under SHA-1-derived filenames.
- Whether the database filename is included in a backup, export, external application workflow, or other external compatibility contract.
- Whether a future algorithm-derived filename can coexist with or locate an existing database without an explicit persisted-data migration.
- Whether the digest's purpose is security-sensitive rather than solely a persisted local identifier.

## Predicate assessment

### `The algorithm selected by the java.security.MessageDigest.getInstance call in General.sha1 is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The reviewed source imports java.security.MessageDigest and calls MessageDigest.getInstance("SHA-1") in General.sha1. SHA-1 is not in the specification's allow-list. Runtime measurement also recorded SHA-1 reaching this governed call.

### `The MessageDigest computation in General.sha1 follows a permitted Get followed by digest(byte[]) sequence.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. General.sha1 obtains a MessageDigest instance and invokes digest.digest(plaintext). The specification permits digest(byte[]) after Get without a separate update call.

### `Existing SQLite databases whose names were derived using the prior SHA-1 result remain accessible after an algorithm change.` — unknown (the evidence does not decide)

Evidence IDs: SRC-002, SUP-001. The evidence establishes that the digest contributes to a SQLite database filename, but it does not establish whether prior releases created files under SHA-1-derived names or whether any migration preserves access to such files.

### `The SHA-1-derived database filename has no consumer outside the application or across a persisted-data compatibility boundary.` — unknown (the evidence does not decide)

Evidence IDs: SRC-002, FLOW-001, SUP-001. The supplied sources establish an in-repository SQLite consumer, but they do not establish the absence of backup, export, external-application, historical-release, or other external consumers.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for newly generated database filenames. Before opening the SHA-256-named SQLite database, derive the legacy SHA-1 name only in an explicitly named legacy-migration helper; when the new file is absent and the legacy file exists, rename the database and its SQLite -journal, -wal, and -shm companions to the new name. Retain the legacy derivation solely for this migration path.

- General.sha1 requests SHA-1 from java.security.MessageDigest, digests its ByteArray parameter, and returns the digest as uppercase hexadecimal text.
- SHA-1 is outside the MessageDigestSpec algorithm allow-list of SHA-256, SHA-384, and SHA-512.
- In 68 recorded application runs, SHA-1 reached the governed call at General.kt:536.
- The reviewed SHA-1 digest value is used as part of a persisted SQLite database filename for subreddit data.
- The supplied evidence does not establish whether the persisted filename is subject to an external or cross-release compatibility contract.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-006

**Strategy:** Use SHA-256 for newly generated database filenames. Before opening the SHA-256-named SQLite database, derive the legacy SHA-1 name only in an explicitly named legacy-migration helper; when the new file is absent and the legacy file exists, rename the database and its SQLite -journal, -wal, and -shm companions to the new name. Retain the legacy derivation solely for this migration path.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update then completes; completion resets the object; `getInstance` selects an implementation through providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents standard SHA algorithm names, case-insensitive naming, output sizes, and Java SE required-algorithm information.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle provider documentation lists SHA-256, SHA-384, and SHA-512 among MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Supports the distinction between Java SE requirements and individual provider support on older platforms.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs federal agencies to transition away from SHA-1 and use SHA-2 or SHA-3 alternatives, and encourages at least SHA-256 where hash interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`, `update`, and `digest` event patterns, the event protocol, and the SHA-256/SHA-384/SHA-512 membership condition.
- [official](https://csrc.nist.gov/files/pubs/fips/180-4/final/docs/fips180-4.pdf) — FIPS PUB 180-4 section 6.1 specifies SHA-1 and its 160-bit message digest.
- [official](https://doi.org/10.6028/NIST.FIPS.180-4) — NIST publishes FIPS PUB 180-4 as the Secure Hash Standard.
