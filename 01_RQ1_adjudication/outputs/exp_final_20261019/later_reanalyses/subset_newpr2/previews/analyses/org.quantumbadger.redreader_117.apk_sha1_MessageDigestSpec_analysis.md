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

General.sha1 calls java.security.MessageDigest.getInstance with the literal "SHA-1", which is outside MessageDigestSpec's permitted SHA-256/SHA-384/SHA-512 algorithm set (C-001, C-002).

## Confirmed facts

- General.sha1 selects the literal SHA-1 algorithm through java.security.MessageDigest.getInstance and returns an uppercase hexadecimal digest of its ByteArray argument.
- The SHA-1 factory selection in General.sha1 violates the MessageDigestSpec algorithm-membership requirement.
- A runtime detector measurement recorded SHA-1 reaching the governed call at General.kt:536 in 68 application runs.
- The resolved General.sha1 caller constructs a subreddit database filename from the digest of the user's username.
- The constructed filename is used as the database-name argument to SQLiteOpenHelper through RawObjectDB.
- The examined evidence establishes a persisted-file-name usage, but does not establish that the filename is exclusively internal or free of backup, export, cross-application, or other external compatibility consumers.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the digest-derived database filename is consumed by backups, exports, shared storage, another application, or any external service or format.
- Whether installed prior releases created files under the SHA-1-derived filename and what cross-release storage compatibility behavior is required.
- Whether the username digest has any security-sensitive role beyond the established persisted filename role.
- Whether the deployed Android runtime and selected provider support a proposed governed replacement algorithm in all supported deployments.

## Predicate assessment

### `The MessageDigest factory algorithm used by General.sha1 is a member of the governed allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. General.sha1 imports java.security.MessageDigest and calls MessageDigest.getInstance with the literal "SHA-1". The verified specification admits only SHA-256, SHA-384, and SHA-512 for the factory algorithm; SHA-1 is not a member.

### `The governed MessageDigest factory call in General.sha1 resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source explicitly imports java.security.MessageDigest, declares the local digest as MessageDigest, and calls MessageDigest.getInstance("SHA-1"). The specification governs java.security.MessageDigest.

### `The digest computation in General.sha1 follows successful MessageDigest acquisition with a permitted digest(byte[]) operation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Within General.sha1, the local MessageDigest is obtained before digest.digest(plaintext) is invoked. The specification permits the digest(byte[]) branch after Get without a separate update call.

### `The digest output used by the identified caller is treated as a persisted identifier rather than only as an in-memory value.` — confirmed (the requirement holds)

Evidence IDs: SRC-002, FLOW-001, CALL-001, SUP-001. The only resolved caller appends General.sha1(user.username.getBytes()) to a database filename. That filename is passed to RawObjectDB, whose constructor passes it to SQLiteOpenHelper, and the derived-consumer analysis classifies this as persistence.

### `The identified digest use has an established security purpose or attacker-relevant security impact.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, FLOW-001, SPEC-001. The supplied source establishes use in a database filename, but does not establish authentication, integrity verification, password storage, signature processing, or another security purpose. A rule allow-list violation alone does not establish such an impact.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for newly computed database filenames. Preserve the SHA-1 derivation solely in a clearly named legacy-name helper to compute the prior filename. Before SQLite opens the database, if the SHA-256 filename does not exist and the legacy SHA-1 filename does, rename the database and its -journal, -wal, and -shm companions to the SHA-256 names. Do not make a method named for SHA-1 compute SHA-256.

- General.sha1 selects the literal SHA-1 algorithm through java.security.MessageDigest.getInstance and returns an uppercase hexadecimal digest of its ByteArray argument.
- The SHA-1 factory selection in General.sha1 violates the MessageDigestSpec algorithm-membership requirement.
- The resolved General.sha1 caller constructs a subreddit database filename from the digest of the user's username.
- The constructed filename is used as the database-name argument to SQLiteOpenHelper through RawObjectDB.
- The examined evidence establishes a persisted-file-name usage, but does not establish that the filename is exclusively internal or free of backup, export, cross-application, or other external compatibility consumers.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-004, C-005, C-006

**Strategy:** Use SHA-256 for newly computed database filenames. Preserve the SHA-1 derivation solely in a clearly named legacy-name helper to compute the prior filename. Before SQLite opens the database, if the SHA-256 filename does not exist and the legacy SHA-1 filename does, rename the database and its -journal, -wal, and -shm companions to the SHA-256 names. Do not make a method named for SHA-1 compute SHA-256.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update then completes; completion resets the object; `getInstance` selects an implementation through providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents standard SHA algorithm names, case-insensitive naming, output sizes, and Java SE required-algorithm information.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle provider documentation lists SHA-256, SHA-384, and SHA-512 among MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Supports the distinction between Java SE requirements and individual provider support on older platforms.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs federal agencies to transition away from SHA-1 and use SHA-2 or SHA-3 alternatives, and encourages at least SHA-256 where hash interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`, `update`, and `digest` event patterns, the event protocol, and the SHA-256/SHA-384/SHA-512 membership condition.
- [official](https://csrc.nist.gov/files/pubs/fips/180-4/final/docs/fips180-4.pdf) — FIPS PUB 180-4 section 6.1 specifies SHA-1 and its 160-bit message digest.
- [official](https://doi.org/10.6028/NIST.FIPS.180-4) — NIST publishes FIPS PUB 180-4 as the Secure Hash Standard.
