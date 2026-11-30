<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm the packaged Okio dependency behind the MD5 digest finding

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

The detector reports that an MD5 value reaches `java.security.MessageDigest.getInstance(String)` through `okio.ByteString.digest$okio`, while the applicable `MessageDigestSpec` permits only SHA-256, SHA-384, or SHA-512. Cached Okio 3.6.0 bytecode shows that this method forwards its string parameter to the digest factory, but does not identify the caller or establish that this cached artifact is the implementation packaged in the APK.

## Why I have not prepared a pull request

No safe PR is ready because the packet does not establish the APK-packaged Okio variant or the repository declaration that controls it. It also provides no authoritative upstream evidence that a particular Okio or parent-version change remediates this behavior; the method generically forwards a caller-provided algorithm. A change from MD5 would additionally require review of consumers that may depend on the digest value or length, and, if another algorithm is selected, validation on the deployed Android provider/runtime configuration.

## Question for the maintainers

Which repository dependency declaration or resolved parent supplies the Okio implementation packaged in the analyzed APK?

## Possible next step

If a migration is desirable, first map the finding to the dependency variant actually packaged in the APK and its controlling declaration or resolved parent. Then identify the caller that supplies MD5 and review whether any persisted, transmitted, externally compared, identity, or security consumer depends on the resulting digest before considering a migration or dependency change.
