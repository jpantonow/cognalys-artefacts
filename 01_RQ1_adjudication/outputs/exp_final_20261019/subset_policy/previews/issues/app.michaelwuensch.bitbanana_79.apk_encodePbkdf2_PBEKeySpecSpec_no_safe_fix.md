<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the PBEKeySpec use in encodePbkdf2

**Repository:** `michaelWuensch/BitBanana`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `encodePbkdf2`
- **Class:** `app.michaelwuensch.bitbanana.util.UtilFunctions`
- **File:** `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java`
- **Specification:** `PBEKeySpecSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The governed four-argument javax.crypto.spec.PBEKeySpec construction received an iteration count of 5000 in measured executions, while the applicable rule requires iterationCount >= 10000. [CLM-001, CLM-002, CLM-003]

## Why I have not prepared a pull request

I have not opened a pull request because the fix would change values the app has already stored, so existing data (for example saved hashes or encrypted values) would stop matching; and I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code.

## Question for the maintainers

Which of the current behaviours above must stay as they are, and would you accept a migration for the rest?

## Possible next step

If a migration is desirable, with your answer I can prepare a change that keeps what must stay and send it for review.
