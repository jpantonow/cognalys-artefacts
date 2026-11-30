<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm packaged Okio artifact before addressing MD5 digest finding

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

Cached bytecode for com.squareup.okio:okio-jvm:3.6.0 shows that ByteString.digest$okio passes its String argument to MessageDigest.getInstance. The detector-associated algorithm is MD5, which is outside the verified MessageDigestSpec allowlist of SHA-256, SHA-384, and SHA-512. The supplied evidence does not establish that this cached artifact is selected or packaged by the application, and no runtime impact is confirmed.

## Why I have not prepared a pull request

No PR is ready because the relevant packaged Okio artifact/version and an editable source or dependency declaration are unresolved. Additionally, replacing MD5 with a SHA-2 algorithm changes digest length, while the digest's persisted, transmitted, protocol, external-comparison, and cross-release contract has not been established.

## Question for the maintainers

Which Okio artifact and version is packaged on the relevant application runtime classpath?

## Possible next step

If a migration is desirable, confirm the packaged Okio artifact/version. If it is the reported implementation, determine whether MD5 outputs from this call are persisted, transmitted, compared externally, or required to remain compatible across releases before deciding whether a dependency update, an exception, or further scope analysis is appropriate.
