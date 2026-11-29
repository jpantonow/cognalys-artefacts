<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm the external digest contract before changing SHA-1 checksum computation

**Repository:** `SchweGELBin/OpenBible2`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `getChecksum`
- **Class:** `com.schwegelbin.openbible.logic.GettersKt`
- **File:** `app/src/main/kotlin/com/schwegelbin/openbible/logic/Getters.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

`getChecksum` in `app/src/main/kotlin/com/schwegelbin/openbible/logic/Getters.kt` calls `MessageDigest.getInstance("SHA-1")`, which violates the configured `MessageDigestSpec` constraint allowing only SHA-256, SHA-384, or SHA-512 variants. The resulting digest is compared with an externally supplied `Translation.sha` value.

## Why I have not prepared a pull request

A client-only replacement of SHA-1 is not ready because the expected digest value is externally produced and its algorithm, encoding, and coordinated migration contract are not established. Changing only this client could cause checksum comparisons to fail or break the update discriminator; the relevant producer-side artifact is outside the available repository evidence.

## Question for the maintainers

What digest algorithm, encoding, and transition behavior does the external translations-index producer require for `Translation.sha`, including support for any legacy SHA-1 values?

## Possible next step

If a migration is desirable, identify and confirm the translations-index producer contract, then plan a coordinated producer/client migration and validate the live update path, including compatibility with legacy index values.
