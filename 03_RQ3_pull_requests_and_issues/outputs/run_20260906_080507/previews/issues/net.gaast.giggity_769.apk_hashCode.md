<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `Wilm0r/giggity`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software security analysis.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `hashCode`
- **Class:** `net.gaast.giggity.Schedule$Item`
- **File:** `app/src/main/java/net/gaast/giggity/Schedule.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `ape`

## Observed behavior

The automated analysis reported:

> expecting one of {SHA-256, SHA-384, SHA-512} but found MD5.

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
