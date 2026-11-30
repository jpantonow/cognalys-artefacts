<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm the packaged Okio artifact associated with the SHA-1 rule finding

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
- **Analysis tool:** `fastbot`

## What the analysis found

The detector confirmed that `okio.ByteString.digest$okio` passes `SHA-1` to a governed `MessageDigest.getInstance` call, which violates the verified algorithm allow-list. The concrete application artifact/version and the digest’s consumer context remain unresolved, so no runtime impact is established by this finding alone.

## Why I have not prepared a pull request

No safe dependency change can be prepared because the packaged Okio artifact, resolved version, and dependency path are unknown. In addition, no version-specific upstream Okio remediation has been identified, and changing the digest algorithm could break unverified persisted, transmitted, externally compared, or cross-release digest contracts. Replacement-algorithm availability also has not been validated for supported deployed runtime/provider configurations.

## Question for the maintainers

Which resolved dependency coordinate and version supplies `okio.ByteString` in the packaged application, and is it declared directly or introduced by a parent dependency?

## Possible next step

If a migration is desirable, resolve the relevant variant’s dependency graph and confirm the artifact packaged by the application. Then obtain authoritative upstream version-range and remediation information before considering an update; any proposed algorithm change should also inventory digest consumers and validate the replacement on supported runtime/provider configurations.
