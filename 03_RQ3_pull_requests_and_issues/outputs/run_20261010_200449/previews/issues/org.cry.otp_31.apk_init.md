<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `chrismiceli/motp`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `<init>`
- **Class:** `org.cry.otp.MD5`
- **File:** `app/src/main/java/org/cry/otp/MD5.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `humanoid`

## Observed behavior

The dynamic analysis reported:

> expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
