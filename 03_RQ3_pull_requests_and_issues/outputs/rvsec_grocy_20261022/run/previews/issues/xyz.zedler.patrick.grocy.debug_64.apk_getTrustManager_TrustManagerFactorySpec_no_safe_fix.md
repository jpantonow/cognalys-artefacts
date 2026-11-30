<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the TrustManagerFactory use in getTrustManager

**Repository:** `patzly/grocy-android`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `MemorizingTrustManager.getTrustManager` in `app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java`.

The source violates the TrustManagerFactorySpec required-predicate requirement on the default-manager path: MemorizingTrustManager(Context) calls getTrustManager(null), which passes null to tmf.init(ks), while the verified rule requires generatedKeyStore evidence for an init(KeyStore) argument. Separately, the same factory acquisition uses literal "X509", which violates the rule's algorithm allowlist of PKIX or SunX509.

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
