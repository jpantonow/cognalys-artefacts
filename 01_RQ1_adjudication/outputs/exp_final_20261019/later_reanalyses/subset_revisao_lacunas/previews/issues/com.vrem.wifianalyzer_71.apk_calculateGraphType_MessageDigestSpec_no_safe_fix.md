<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in calculateGraphType

**Repository:** `VREMSoftwareDevelopment/WifiAnalyzer`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `GraphWrapper.calculateGraphType` in `app/src/main/kotlin/com/vrem/wifianalyzer/wifi/graphutils/GraphWrapper.kt`.

GraphWrapper.calculateGraphType calls java.security.MessageDigest.getInstance with the literal "MD5", which is outside the MessageDigestSpec factory-algorithm allow-list of SHA-256, SHA-384, and SHA-512. The update/digest call order is separately conforming; the confirmed cause is the reported constraint violation.

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
