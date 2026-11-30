<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# MemorizingTrustManager default trust fallback policy

**Repository:** `patzly/grocy-android`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `MemorizingTrustManager.getTrustManager` in `app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java`.

I found that the default constructor passes null to `TrustManagerFactory.init(ks)`, which requests the platform default trust store, and requests X509. The rule expects a generated KeyStore for this call and PKIX or SunX509 instead.

I didn't open a pull request because replacing this fallback requires a trust-policy choice and may change accepted certificate chains across supported providers and devices. I found that the default path uses platform-default roots and X509 rather than an explicit generated KeyStore with PKIX or SunX509; is that intentional? If the current behavior is intentional, this issue can simply be closed.

Otherwise I'm happy to prepare a small change after you choose whether this path should retain platform roots, use only the application store, or combine them.

Thanks!
