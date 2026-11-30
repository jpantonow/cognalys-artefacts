<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `freeotp/freeotp-android`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

ares flagged `EncryptedKey.encrypt` in `mobile/src/androidTest/java/org/fedorahosted/freeotp/EncryptedKeyTest.java`.

> the key given to Cipher.init carries a key-origin predicate the rule does not admit

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
