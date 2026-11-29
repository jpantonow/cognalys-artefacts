<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the KeyGenerator use in getOrCreateKey — would you be open to a pull request?

**Repository:** `thatSFguy/meshcore-mobile-app`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `KeystoreSecretVault.getOrCreateKey` in `androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt`.

> the observed call sequence is not one KeyGeneratorSpec accepts

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
