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

General.sha1 passes the literal SHA-1 to MessageDigest.getInstance, outside the reported algorithm allowlist. The subsequent digest(byte[]) call is permitted by the rule's call sequence. [C1, C2; SPEC-001]

## Confirmed facts

- General.sha1 selects java.security.MessageDigest with the literal SHA-1 and hashes its byte-array argument.
- SHA-1 reached the governed call in 68 reported application runs; this measurement alone does not establish the input or downstream impact.
- The digest is used in a persisted subreddit database filename, rather than an identified authentication or integrity comparison.
- The filename is passed to a SQLiteOpenHelper subclass that reads and writes database records.
- The repository rename-safety assessment lists one sha1 reference, in RedditSubredditManager; its assessment is lexical.

## Unsupported hypotheses

None reported.

## Missing evidence

- Do the application's applicable backup or restore rules preserve or depend on this database filename?
- Does any identified external consumer rely on the filename? The bounded consumer analysis does not establish this.
- What security impact, if any, follows from this particular filename use?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384 or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The reviewed call passes the literal SHA-1; the same value was measured at the call during application runs.

### `On the successful factory path, digest(byte[]) is called on the acquired MessageDigest after the factory call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source assigns the factory result to digest and subsequently calls digest.digest(plaintext). An explicit update is not required for this overload. This establishes call order, not satisfaction of the algorithm constraint.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for new database filenames. Before opening a database, migrate an existing SHA-1-named database and its -journal, -wal, and -shm companions when the new name does not exist. Retain the old derivation only in an explicitly named legacy migration helper.

- General.sha1 selects java.security.MessageDigest with the literal SHA-1 and hashes its byte-array argument.
- SHA-1 reached the governed call in 68 reported application runs; this measurement alone does not establish the input or downstream impact.
- The digest is used in a persisted subreddit database filename, rather than an identified authentication or integrity comparison.
- The filename is passed to a SQLiteOpenHelper subclass that reads and writes database records.
- The repository rename-safety assessment lists one sha1 reference, in RedditSubredditManager; its assessment is lexical.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Use SHA-256 for new database filenames. Before opening a database, migrate an existing SHA-1-named database and its -journal, -wal, and -shm companions when the new name does not exist. Retain the old derivation only in an explicitly named legacy migration helper.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest computes digests and selects the algorithm through getInstance.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — SHA-256 is required by Java SE 8.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/MessageDigest.html) — SHA-256 is required by Java SE 17.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — SHA-1 and SHA-256 have different digest lengths.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST recommends moving security uses of SHA-1 to SHA-2 or SHA-3.
- [official](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) — Algorithm transitions can require agreement and backward-compatibility measures.
- [official](https://docs.oracle.com/en/java/javase/15/docs/api/java.base/javax/crypto/Mac.html) — javax.crypto.Mac provides message authentication using a key.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The factory event has one- and two-argument getInstance patterns and constrains algorithm to three hyphenated SHA-2 names.
