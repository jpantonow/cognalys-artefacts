<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the IvParameterSpec use in decrypt

**Repository:** `yogeshpaliyal/KeyPass`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `CryptoManager.decrypt` in `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt`.

The dynamic analysis observed this violation while the app ran: no randomized source of the iv given to IvParameterSpec(byte[]) was observed.

I have not opened a pull request because the key lives in the Android Keystore and is set up so that the Keystore picks the IV itself, so encrypting with an IV chosen by the app would fail on the device every time. Should the Keystore keep choosing the IV for this key, with the app storing the IV it returns next to the encrypted data?

If so, I can prepare a change that keeps that and send it for review.

Thanks!
