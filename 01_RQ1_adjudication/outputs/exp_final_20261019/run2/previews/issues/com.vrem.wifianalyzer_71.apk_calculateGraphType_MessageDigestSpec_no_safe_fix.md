<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarification requested: MD5-based graph-type discriminator contract

**Repository:** `VREMSoftwareDevelopment/WifiAnalyzer`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `calculateGraphType`
- **Class:** `com.vrem.wifianalyzer.wifi.graphutils.GraphWrapper`
- **File:** `app/src/main/kotlin/com/vrem/wifianalyzer/wifi/graphutils/GraphWrapper.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

`GraphWrapper.calculateGraphType` passes the literal `MD5` to the governed message-digest factory. MD5 is outside the applicable allow-list, which permits SHA-256, SHA-384, and SHA-512 variants. The available evidence confirms this policy violation but does not confirm a specific runtime security impact.

## Why I have not prepared a pull request

No safe PR is ready because the packet does not establish how TYPE1, TYPE2, and TYPE3 were derived or what replacement comparison values would preserve classification across supported package identities and build variants, including the parallel use. In addition, the available validation does not confirm that a chosen replacement digest algorithm is available through deployed Android providers.

## Question for the maintainers

What package-identity and build-variant-to-graph-size classification mapping do TYPE1, TYPE2, and TYPE3 encode, including for the confirmed parallel MD5 derivation?

## Possible next step

If a migration is desirable, confirm the discriminator mapping and supported Android provider expectations, then evaluate a coordinated replacement of the digest algorithm and all dependent comparison values.
