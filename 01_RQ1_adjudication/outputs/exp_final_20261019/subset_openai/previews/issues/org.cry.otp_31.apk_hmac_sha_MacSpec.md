<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `chrismiceli/motp`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `hmac_sha`
- **Class:** `org.cry.otp.TOTP`
- **File:** `app/src/main/java/org/cry/otp/TOTP.java`
- **Specification:** `MacSpec`
- **Analysis tool:** `RVSec`

## Observed behavior

The dynamic analysis reported:

> expecting one of HmacSHA256,HmacSHA384,HmacSHA512,HmacPBESHA1,PBEWithHmacSHA1,PBEWithHmacSHA224,PBEWithHmacSHA256,PBEWithHmacSHA384,PBEWithHmacSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found HmacSHA1

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
