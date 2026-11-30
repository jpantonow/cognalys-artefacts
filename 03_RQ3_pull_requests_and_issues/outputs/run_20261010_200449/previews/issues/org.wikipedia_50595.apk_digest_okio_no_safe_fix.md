<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify the resolved Okio artifact reported for MD5 digest use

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

The detector's cached Okio bytecode shows that `ByteString.digest$okio(String)` passes its algorithm argument to `MessageDigest.getInstance(String)`, and the rendered diagnostic identifies `MD5` at a rule constrained to SHA-256, SHA-384, or SHA-512. This confirms the detector constraint for its cached third-party target; it does not establish that this application resolves or ships that artifact.

## Why I have not prepared a pull request

No PR is ready because the application's resolved/package-shipped Okio coordinate and version are unknown, so there is no safe dependency-edit target. The available material also does not identify an authoritative upstream fixed version or supported remediation. In addition, any replacement would require confirming that digest values have no persisted, transmitted, protocol, identity, security, external-program, or cross-release compatibility contract.

## Question for the maintainers

Which resolved and packaged Okio coordinate/version introduces the reported `ByteString.digest$okio` implementation, and through which direct dependency or resolved parent is it selected?

## Possible next step

If a migration is desirable, provide the resolved dependency/package evidence for Okio (including the selecting dependency path). With that identity established, evaluate whether upstream documents a supported version transition and whether the relevant digest values are subject to compatibility contracts before proposing a change.
