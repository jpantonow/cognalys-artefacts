<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in calculateChildType

**Repository:** `VREMSoftwareDevelopment/WifiAnalyzer`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `AccessPointsAdapterData.calculateChildType` in `app/src/main/kotlin/com/vrem/wifianalyzer/wifi/accesspoint/AccessPointsAdapterData.kt`.

I saw that `calculateChildType` passes `MD5` to `MessageDigest.getInstance`, which RVSec does not accept here, and calls `update` before `digest`. MD5 can produce the same digest for different inputs, so it is not safe when the app needs to distinguish between them.

I didn't open a pull request because I couldn't find a change that keeps the current behaviour intact. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer, I can prepare a change and send it for review.

Thanks!
