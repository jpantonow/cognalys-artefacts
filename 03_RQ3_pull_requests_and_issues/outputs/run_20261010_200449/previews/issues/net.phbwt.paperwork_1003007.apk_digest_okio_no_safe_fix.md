<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm resolved Okio ownership for detected MD5 MessageDigest use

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

The detector-reported external target associates an MD5 `java.security.MessageDigest` factory call with `okio.ByteString.digest$okio`. This violates the verified `MessageDigestSpec` algorithm-membership constraint. The supplied evidence confirms the constraint violation in the reported target, but does not establish that this checkout resolves or packages that implementation. No runtime security impact is confirmed by the supplied status.

## Why I have not prepared a pull request

No safe dependency or source change can be prepared because the owning resolved artifact and version are unknown, and there is no authoritative upstream remediation identifying an affected Okio version or fixed replacement. Additionally, changing an MD5 digest could affect unresolved output-compatibility contracts for persisted, transmitted, protocol, identity, cache-key, or cross-release comparison consumers.

## Question for the maintainers

Does this project's resolved dependency graph include the Okio implementation containing `okio.ByteString.digest$okio`, and if so, which artifact/version provides it and whether it is direct or transitive?

## Possible next step

If a migration is desirable, inspect the resolved dependency graph to establish whether the reported Okio implementation is present, its exact artifact/version, and its direct or transitive ownership. If present, assess the relevant digest-output compatibility contracts before considering remediation.
