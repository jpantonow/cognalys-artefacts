<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify compatibility requirements for SHA-1-derived RawObjectDB filenames

**Repository:** `QuantumBadger/RedReader`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `sha1`
- **Class:** `org.quantumbadger.redreader.common.General`
- **File:** `src/main/java/org/quantumbadger/redreader/common/General.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `ape`

## What the analysis found

`General.sha1` calls `MessageDigest.getInstance("SHA-1")`, which is outside the configured `MessageDigestSpec` allow-list of SHA-256, SHA-384, and SHA-512. The resulting digest is used to name persisted RawObjectDB files.

## Why I have not prepared a pull request

No PR is ready because changing the digest algorithm would change persisted filenames, and the available evidence does not establish whether existing SHA-1-derived names must remain discoverable or be migrated. If a replacement is approved, its availability on supported Android runtimes/providers also requires review or device validation.

## Question for the maintainers

Must upgraded versions continue to discover RawObjectDB files whose persisted filenames were derived with SHA-1 by earlier releases or another producer, or may those files be invalidated?

## Possible next step

If a migration is desirable, confirm the persisted-filename compatibility contract. If legacy names must remain discoverable, define the intended lookup or migration behavior before selecting an algorithm change; otherwise, approve invalidation and review the selected replacement on supported Android runtimes/providers.
