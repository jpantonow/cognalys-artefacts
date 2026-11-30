<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm packaged Okio version for reported MD5 digest use

**Repository:** `square/okio`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `digest$okio`
- **Class:** `okio.ByteString`
- **File:** `okio.ByteString`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `ape`

## What the analysis found

The reported dependency-rule constraint attributes an MD5 selection to `java.security.MessageDigest` acquisition in third-party `okio.ByteString.digest$okio`. Inspected bytecode confirms the digest acquisition, update, digest, and returned `ByteString` flow. MD5 is outside the rule’s SHA-256/SHA-384/SHA-512 allow-list. The available evidence does not establish a runtime security impact.

## Why I have not prepared a pull request

No PR is ready because the packaged Okio artifact and version are unverified, and no authoritative supported remediation or later remediated version has been established. In addition, the compatibility contract for digest outputs is unresolved: they may be persisted, transmitted, protocol-visible, externally compared, or compared with prior-release values.

## Question for the maintainers

Which exact Okio coordinate and version is packaged in the APK for the reported `okio.ByteString.digest$okio` MD5 path?

## Possible next step

If a migration is desirable, establish the APK’s packaged Okio coordinate and version. Then assess consumers of outputs from this digest path before selecting any authorized, compatibility-preserving remediation.
