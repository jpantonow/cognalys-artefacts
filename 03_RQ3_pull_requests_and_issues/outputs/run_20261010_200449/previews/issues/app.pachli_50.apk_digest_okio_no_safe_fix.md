<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm the packaged Okio artifact/version for the MD5 digest finding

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

The detector associated a `MessageDigest` acquisition with `MD5`, outside its allowed SHA-256/SHA-384/SHA-512 set. The inspected cached Okio implementation shows that `digest$okio` accepts the algorithm as a parameter, but the cached `okio-jvm:3.9.1` artifact does not match the declared Okio `3.16.4` dependency and cannot be tied to the analyzed application artifact.

## Why I have not prepared a pull request

No dependency or source target can be selected because the artifact/version containing the reported class in the analyzed application is unresolved. In addition, changing an MD5-derived `ByteString` could affect persisted, transmitted, protocol, identity, external-comparison, or cross-release value contracts that have not been established.

## Question for the maintainers

Can you confirm which resolved or packaged Okio artifact/version supplied `okio.ByteString.digest$okio` in the analyzed application?

## Possible next step

If a migration is desirable, resolve the dependency graph or inspect the packaged application to identify the Okio artifact/version containing `okio.ByteString.digest$okio`; only then evaluate an appropriate change and its compatibility contract.
