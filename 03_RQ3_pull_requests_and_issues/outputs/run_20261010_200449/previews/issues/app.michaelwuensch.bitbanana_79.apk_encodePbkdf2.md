<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `michaelWuensch/BitBanana`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `encodePbkdf2`
- **Class:** `app.michaelwuensch.bitbanana.util.UtilFunctions`
- **File:** `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java`
- **Specification:** `SecretKeyFactorySpec`
- **Analysis tool:** `ape`

## Observed behavior

The dynamic analysis reported:

> expecting one of PBKDF2WithHmacSHA512,PBKDF2WithHmacSHA384,PBKDF2WithHmacSHA256,PBKDF2WithHmacSHA224,PBEWithHmacSHA512AndAES_128,PBEWithHmacSHA384AndAES_128,PBEWithHmacSHA224AndAES_128,PBEWithHmacSHA256AndAES_128,PBEWithHmacSHA224AndAES_256,PBEWithHmacSHA256AndAES_256,PBEWithHmacSHA384AndAES_256,PBEWithHmacSHA512AndAES_256 but found PBKDF2WithHmacSHA1

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
