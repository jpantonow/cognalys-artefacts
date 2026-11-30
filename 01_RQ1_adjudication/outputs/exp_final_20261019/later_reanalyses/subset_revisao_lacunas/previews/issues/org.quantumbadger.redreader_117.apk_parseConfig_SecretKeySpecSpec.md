<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `QuantumBadger/RedReader`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `General.parseConfig` in `src/main/java/org/quantumbadger/redreader/common/General.kt`.

> the keyMaterial given to SecretKeySpec(byte[], String) was not observed to have been prepared by a Key.getEncoded()

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
