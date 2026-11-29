<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SecretKeySpec use in hmac_sha — would you be open to a pull request?

**Repository:** `chrismiceli/motp`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `TOTP.hmac_sha` in `app/src/main/java/org/cry/otp/TOTP.java`.

> expecting one of AES,HMACSHA256,HMACSHA384,HMACSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found RAW

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
