<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the KeyStore use in load

**Repository:** `patzly/grocy-android`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `X509KeyStoreFile.load` in `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java`.

On the existing-file path, the same KeyStore receives load(null, null) and then a second load, which the reported order does not permit. On the missing-file initialization path, save can call store after the initial load without a preceding setEntry, also outside the modeled order.

I have not opened a pull request because every version I wrote changed what the app does in a case it handles today. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
