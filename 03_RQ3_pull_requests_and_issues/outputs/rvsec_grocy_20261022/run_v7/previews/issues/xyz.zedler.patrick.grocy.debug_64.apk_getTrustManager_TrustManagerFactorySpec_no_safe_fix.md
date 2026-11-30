<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Possible TrustManagerFactory issue in MemorizingTrustManager.getTrustManager

**Repository:** `patzly/grocy-android`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `MemorizingTrustManager.getTrustManager` in `app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java`.

While reviewing a reported TrustManagerFactory finding in MemorizingTrustManager.getTrustManager, the analysis confirmed the reported condition but found that it needs no change, and separately the source does appear to break another requirement the same specification states: The governed TrustManagerFactory acquisition uses an algorithm allowed by the specification: PKIX or SunX509. The source calls TrustManagerFactory.getInstance("X509"). The specification allows only the exact values PKIX and SunX509, so X509 does not meet this constraint.

I have not opened a pull request because this is not the condition that was originally reported, and I would rather check with you before changing anything. Does this reflect the intended behaviour, or would you like me to prepare a patch for it?

If you would like a change here, I can prepare one and validate that the project still builds.

Thanks!
