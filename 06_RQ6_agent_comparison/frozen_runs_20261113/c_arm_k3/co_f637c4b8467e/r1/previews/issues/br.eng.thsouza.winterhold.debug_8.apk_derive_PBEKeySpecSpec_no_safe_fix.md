<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the PBEKeySpec use in derive

**Repository:** `ThHSzR/winterhold`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `WebAccessUsers.derive` in `android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt`.

The dynamic analysis observed this violation while the app ran: the second argument was not observed to come from a randomized source.

I have not opened a pull request because I could not find a change that keeps the current behaviour intact. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
