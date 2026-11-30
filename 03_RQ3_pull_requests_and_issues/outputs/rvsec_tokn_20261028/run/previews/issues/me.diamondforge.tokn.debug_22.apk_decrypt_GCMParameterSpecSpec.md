<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `tokn-authenticator/tokn`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `KeystoreManager.decrypt` in `core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt`.

> the IV material was not observed to come from a randomized source

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
