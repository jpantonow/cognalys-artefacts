<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify ownership of packaged Okio ByteString MD5 digest call

**Repository:** `square/okio`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `digest$okio`
- **Class:** `okio.ByteString`
- **File:** `okio.ByteString`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The detector associates the `java.security.MessageDigest` factory call in packaged third-party `okio.ByteString.digest$okio` code with MD5, outside the MessageDigest rule's SHA-2 allow-list. The observed update-then-digest order is conforming and is not the reported cause.

## Why I have not prepared a pull request

No repository source target or uniquely attributable declared dependency has been identified, so a dependency change cannot be safely prepared. Additionally, replacing MD5 with SHA-2 would change digest length and requires review of persisted, transmitted, cross-release, or externally compared digest values, plus confirmation of algorithm availability on deployed Android runtimes/providers.

## Question for the maintainers

Which resolved artifact—`okio:3.7.0` or `okio-jvm:3.7.0`—supplies the packaged `okio.ByteString` class containing `digest$okio` in the APK?

## Possible next step

If a migration is desirable, establish APK artifact provenance for the packaged class. Once the owning artifact and version are confirmed, review digest-value compatibility and deployed provider support before considering an upgrade or other change.
