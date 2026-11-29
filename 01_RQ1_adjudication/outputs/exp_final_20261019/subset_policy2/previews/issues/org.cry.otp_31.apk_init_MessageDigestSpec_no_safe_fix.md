<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in <init>

**Repository:** `chrismiceli/motp`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `<init>`
- **Class:** `org.cry.otp.MD5`
- **File:** `app/src/main/java/org/cry/otp/MD5.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The governed java.security.MessageDigest.getInstance call in the MD5 constructor is passed the literal "MD5", which is outside the MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512.

## Why I have not prepared a pull request

I have not opened a pull request because the value is fixed by a protocol or another component the code has to work with.

## Question for the maintainers

Which of the current behaviours above must stay as they are, and would you accept a migration for the rest?

## Possible next step

If a migration is desirable, with your answer I can prepare a change that keeps what must stay and send it for review.
