<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `sha1`

**Project:** `org.quantumbadger.redreader_117.apk`  
**Class:** `org.quantumbadger.redreader.common.General`  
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
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

General.sha1 calls MessageDigest.getInstance("SHA-1"), outside the reported algorithm allow-list; SHA-1 was also measured at the call. The digest(byte[]) sequence is separately permitted. [C1, C2, SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The reviewed factory call is java.security.MessageDigest.getInstance("SHA-1"); SHA-1 is outside the verified rule's literal allow-list.
- The runtime detector measured SHA-1 at the governed call in 68 application runs.
- The identified use derives a database filename locally from the username and passes it to the application's SQLite helper.
- SHA-1 and SHA-256 have different digest lengths, so their full hexadecimal representations have different lengths.

## Unsupported hypotheses

None reported.

## Missing evidence

- The bounded evidence does not establish whether any backup, export, or external consumer relies on the database filename.
- The security significance of this filename derivation is not established.

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. General.sha1 passes the literal SHA-1. Runtime measurement also observed SHA-1 at the governed call.

### `On successful acquisition, digest(byte[]) is invoked after the factory call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The returned MessageDigest is assigned to digest and then receives plaintext through digest(byte[]). This branch does not require a separate update call. The algorithm constraint is assessed separately.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for new database names. Before opening a database, migrate an existing legacy-named database and its -journal, -wal and -shm companions when the new name is absent. Retain SHA-1 only in an explicitly named legacy-name helper. Do not overwrite an existing new-name database.

- The reviewed factory call is java.security.MessageDigest.getInstance("SHA-1"); SHA-1 is outside the verified rule's literal allow-list.
- The runtime detector measured SHA-1 at the governed call in 68 application runs.
- The identified use derives a database filename locally from the username and passes it to the application's SQLite helper.
- SHA-1 and SHA-256 have different digest lengths, so their full hexadecimal representations have different lengths.
- A security impact or authentication purpose for this digest has not been established.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Use SHA-256 for new database names. Before opening a database, migrate an existing legacy-named database and its -journal, -wal and -shm companions when the new name is absent. Retain SHA-1 only in an explicitly named legacy-name helper. Do not overwrite an existing new-name database.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest computes digests and selects the algorithm through getInstance.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — SHA-256 is required by Java SE 8.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/MessageDigest.html) — SHA-256 is required by Java SE 17.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — SHA-1 and SHA-256 have different digest lengths.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST recommends moving security uses of SHA-1 to SHA-2 or SHA-3.
- [official](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) — Algorithm transitions can require agreement and backward-compatibility measures.
- [official](https://docs.oracle.com/en/java/javase/15/docs/api/java.base/javax/crypto/Mac.html) — javax.crypto.Mac provides message authentication using a key.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The factory event has one- and two-argument getInstance patterns and constrains algorithm to three hyphenated SHA-2 names.
