<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for MessageDigestSpec finding in md5

**Repository:** `ounben/AMARadio`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `md5`
- **Class:** `com.ounben.amaradio.Utils`
- **File:** `app/src/main/kotlin/com/ounben/amaradio/Utils.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The reported constraint violation is caused by Utils.String.md5 calling java.security.MessageDigest.getInstance with the compile-time literal "MD5", which is outside the verified allow-list of SHA-256, SHA-384, and SHA-512.

## Why I have not prepared a pull request

I have not opened a pull request yet because original_code must occur exactly once; original_code must occur exactly once, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
