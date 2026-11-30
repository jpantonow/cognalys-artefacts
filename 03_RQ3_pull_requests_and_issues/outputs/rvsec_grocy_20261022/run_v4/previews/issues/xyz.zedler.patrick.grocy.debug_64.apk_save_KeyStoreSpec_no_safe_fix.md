<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the KeyStore use in save

**Repository:** `patzly/grocy-android`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `X509KeyStoreFile.save` in `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java`.

In load(boolean), the conditional create-new route assigns keyStore from KeyStore.getInstance("BKS"), loads it, and invokes save(), whose Store event occurs without a preceding SetEntry on that newly created KeyStore object. This violates KeyStoreSpec's modeled write order.

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
