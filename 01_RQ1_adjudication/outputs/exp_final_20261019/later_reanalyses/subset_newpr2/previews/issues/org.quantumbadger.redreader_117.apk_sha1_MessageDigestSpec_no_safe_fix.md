<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in sha1

**Repository:** `QuantumBadger/RedReader`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `sha1`
- **Class:** `org.quantumbadger.redreader.common.General`
- **File:** `src/main/java/org/quantumbadger/redreader/common/General.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

General.sha1 calls java.security.MessageDigest.getInstance with the literal "SHA-1", which is outside MessageDigestSpec's permitted SHA-256/SHA-384/SHA-512 algorithm set (C-001, C-002).

## Why I have not prepared a pull request

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code.

## Question for the maintainers

Which of the current behaviours above must stay as they are, and would you accept a migration for the rest?

## Possible next step

If a migration is desirable, with your answer I can prepare a change that keeps what must stay and send it for review.
