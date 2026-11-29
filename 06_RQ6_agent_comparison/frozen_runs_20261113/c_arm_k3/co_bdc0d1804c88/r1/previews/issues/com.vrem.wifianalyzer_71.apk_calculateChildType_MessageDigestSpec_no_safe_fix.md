<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in calculateChildType

**Repository:** `VREMSoftwareDevelopment/WifiAnalyzer`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `AccessPointsAdapterData.calculateChildType` in `app/src/main/kotlin/com/vrem/wifianalyzer/wifi/accesspoint/AccessPointsAdapterData.kt`.

In `calculateChildType`, `MessageDigest.getInstance` is called with `MD5`, while RVSec expects SHA-256, SHA-384, or SHA-512. The digest is folded into an integer compared with fixed TYPE constants, which are not recomputed by the same path. MD5 is not suitable where collision resistance is needed.

I didn't open a pull request because I could not find a change that keeps the current behaviour intact. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer, I can prepare a change and send it for review.

Thanks!
