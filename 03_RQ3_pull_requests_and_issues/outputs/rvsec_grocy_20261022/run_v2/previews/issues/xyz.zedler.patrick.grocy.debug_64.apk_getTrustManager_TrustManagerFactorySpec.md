<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `patzly/grocy-android`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `MemorizingTrustManager.getTrustManager` in `app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java`.

> a null KeyStore given to TrustManagerFactory.init requests the platform default trust store, whose loading was not observed

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
