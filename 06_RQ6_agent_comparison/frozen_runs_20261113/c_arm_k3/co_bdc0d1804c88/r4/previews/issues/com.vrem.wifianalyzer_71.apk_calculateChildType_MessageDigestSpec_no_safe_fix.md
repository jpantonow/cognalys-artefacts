<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in calculateChildType

**Repository:** `VREMSoftwareDevelopment/WifiAnalyzer`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `AccessPointsAdapterData.calculateChildType` in `app/src/main/kotlin/com/vrem/wifianalyzer/wifi/accesspoint/AccessPointsAdapterData.kt`.

I saw that `calculateChildType` uses MD5 at runtime, although RVSec expects SHA-256, SHA-384, or SHA-512. MD5 is vulnerable to collisions, so it cannot reliably distinguish different inputs where collision resistance is needed. The code folds the digest into an integer and compares it with fixed TYPE constants.

I didn't open a pull request because I couldn't find a change that preserves the current behavior. I don't know whether simply replacing MD5 would preserve the discriminator. Is there a constraint I may be missing, and would you be open to a change here?

I can prepare a change for review based on your answer.

Thanks!
