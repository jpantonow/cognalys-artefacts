<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify SHA-1 algorithm selection for Helper.getFingerprint

**Repository:** `M66B/FairEmail`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `getFingerprint`
- **Class:** `eu.faircode.email.Helper`
- **File:** `app/src/main/java/eu/faircode/email/Helper.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

`Helper.getFingerprint` passes its `hash` parameter to `java.security.MessageDigest.getInstance(String)`, and SHA-1 was confirmed to reach that factory call. SHA-1 is outside the applicable MessageDigestSpec allow-list. The packet does not establish where SHA-1 is selected or conclusively bind the supplied caller to this two-argument target.

## Why I have not prepared a pull request

No PR is ready because replacing the parameter at the factory would bypass the method's unresolved algorithm-selection semantics. The available evidence also does not identify the relevant caller/source location or establish whether expected digest values used in comparisons are recomputed in-process versus retained or externally supplied; moving from SHA-1 to SHA-256 changes the digest representation.

## Question for the maintainers

Which source location selects the `hash` value that reaches `Helper.getFingerprint`, and can you confirm whether changing that selection from SHA-1 would preserve all supported caller behavior and comparisons of the returned hexadecimal digest?

## Possible next step

If a migration is desirable, locate and review the algorithm-selection source and all supported callers, then verify the lifecycle of every expected digest value involved in comparisons before deciding whether and where to update the selected algorithm.
