<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SecretKeyFactory use in encodePbkdf2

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

The governed SecretKeyFactory.getInstance call uses literal PBKDF2WithHmacSHA1, which is not in SecretKeyFactorySpec's explicit algorithm allowlist; the acquisition precedes generateSecret, so the confirmed reported cause is the algorithm constraint rather than call ordering (C-001, C-002, C-005).

## Why I have not prepared a pull request

I have not opened a pull request because the fix would change values the app has already stored, so existing data (for example saved hashes or encrypted values) would stop matching; and I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code.

## Question for the maintainers

Which of the current behaviours above must stay as they are, and would you accept a migration for the rest?

## Possible next step

If a migration is desirable, with your answer I can prepare a change that keeps what must stay and send it for review.
