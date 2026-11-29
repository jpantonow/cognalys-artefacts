<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for SecretKeyFactorySpec finding in encodePbkdf2

**Repository:** `michaelWuensch/BitBanana`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `encodePbkdf2`
- **Class:** `app.michaelwuensch.bitbanana.util.UtilFunctions`
- **File:** `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java`
- **Specification:** `SecretKeyFactorySpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The governed SecretKeyFactory.getInstance call in encodePbkdf2 uses the literal PBKDF2WithHmacSHA1. That literal is excluded from the SecretKeyFactory rule's explicit algorithm allowlist, while the source establishes that the resulting factory is subsequently used to generate the derived secret. [CLM-001, CLM-002, CLM-003]

## Why I have not prepared a pull request

I have not opened a pull request yet because USER_OPTION_NEUTRALIZED; STORED_DERIVED_VALUE_CHANGED; OBSOLETE_CHECKED_EXCEPTION_CATCH; OBSOLETE_CHECKED_EXCEPTION_CATCH; OBSOLETE_CHECKED_EXCEPTION_CATCH; OBSOLETE_CHECKED_EXCEPTION_CATCH, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
