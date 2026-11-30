<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `wolpi/prim-ftpd`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `BaseRC4Cipher.init` in `sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java`.

> expecting one of AES,HMACSHA256,HMACSHA384,HMACSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found ARCFOUR

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
