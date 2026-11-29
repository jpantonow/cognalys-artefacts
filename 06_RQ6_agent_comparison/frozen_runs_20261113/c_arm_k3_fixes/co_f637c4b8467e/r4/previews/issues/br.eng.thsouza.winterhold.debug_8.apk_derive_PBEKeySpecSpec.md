<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the PBEKeySpec use in derive — would you be open to a pull request?

**Repository:** `ThHSzR/winterhold`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `WebAccessUsers.derive` in `android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt`.

> the second argument was not observed to come from a randomized source

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
