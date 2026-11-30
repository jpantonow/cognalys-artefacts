<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Possible TrustManagerFactory issue in BackportTrustManager.getSystemTrustManager

**Repository:** `AntennaPod/AntennaPod`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `BackportTrustManager.getSystemTrustManager` in `net/ssl/src/main/java/de/danoeh/antennapod/net/ssl/BackportTrustManager.java`.

While reviewing a reported TrustManagerFactory finding in BackportTrustManager.getSystemTrustManager, the analysis did not confirm the reported condition, but the source does appear to break another requirement the same specification states: Every KeyStore argument passed to the governed TrustManagerFactory.init(KeyStore) calls has the generatedKeyStore evidence required by the specification. create() directly calls getSystemTrustManager(null), which forwards null to factory.init(keystore). Null is not a KeyStore argument that can possess the specification's required generatedKeyStore predicate. The specification requires generatedKeyStore evidence for the KeyStore initialization route.

I have not opened a pull request because this is not the condition that was originally reported, and I would rather check with you before changing anything. Does this reflect the intended behaviour, or would you like me to prepare a patch for it?

If you would like a change here, I can prepare one and validate that the project still builds.

Thanks!
