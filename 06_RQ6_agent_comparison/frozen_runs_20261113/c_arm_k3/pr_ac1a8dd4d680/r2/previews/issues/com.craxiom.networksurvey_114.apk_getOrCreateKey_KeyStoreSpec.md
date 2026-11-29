<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the KeyStore use in getOrCreateKey — would you be open to a pull request?

**Repository:** `christianrowlands/android-network-survey`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `CryptoManager.getOrCreateKey` in `networksurvey/src/main/java/com/craxiom/networksurvey/util/CryptoManager.kt`.

> the observed call sequence is not one KeyStoreSpec accepts

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
