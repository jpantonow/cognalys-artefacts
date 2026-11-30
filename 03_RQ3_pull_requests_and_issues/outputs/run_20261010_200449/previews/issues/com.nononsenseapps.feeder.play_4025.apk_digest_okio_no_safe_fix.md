<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm the resolved Okio artifact behind the MD5 detector finding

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

The detector-associated cached `okio-jvm:3.9.1` bytecode passes a String argument of `MD5` directly to `MessageDigest.getInstance(String)`, which is outside the verified MessageDigest CrySL allow-list. The governed factory/update/digest sequence is established in that cached bytecode, but the available evidence does not establish that this artifact is resolved or shipped by this repository.

## Why I have not prepared a pull request

No project-owned source is available for the reported method, and the appropriate dependency edit target is undetermined: the repository declares `com.squareup.okio:okio 3.16.2`, while the examined bytecode came from cached `okio-jvm:3.9.1`. There is also no authoritative upstream statement identifying an affected version and a fixed replacement. A dependency upgrade or algorithm change would additionally require review of the digest compatibility contract and deployed runtime provider behavior.

## Question for the maintainers

Can you provide the resolved dependency graph or packaged-artifact inventory for the affected build that identifies the Okio artifact and version supplying `okio.ByteString`?

## Possible next step

If a migration is desirable, first establish the resolved and packaged Okio artifact from the affected build. If it confirms a relevant shipped dependency, assess whether an authoritative upstream remediation exists and whether changing the digest behavior is compatible with downstream use of the returned `ByteString`.
