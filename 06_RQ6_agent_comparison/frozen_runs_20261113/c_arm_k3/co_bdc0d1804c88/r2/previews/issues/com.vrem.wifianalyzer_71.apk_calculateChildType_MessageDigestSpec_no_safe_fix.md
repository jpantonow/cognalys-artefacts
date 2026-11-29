<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in calculateChildType

**Repository:** `VREMSoftwareDevelopment/WifiAnalyzer`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `AccessPointsAdapterData.calculateChildType` in `app/src/main/kotlin/com/vrem/wifianalyzer/wifi/accesspoint/AccessPointsAdapterData.kt`.

MessageDigest.getInstance receives the literal MD5, outside the reported algorithm allow-list; the runtime measurement also recorded MD5 (C1, C2).

I have not opened a pull request because I could not find a change that keeps the current behaviour intact. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
