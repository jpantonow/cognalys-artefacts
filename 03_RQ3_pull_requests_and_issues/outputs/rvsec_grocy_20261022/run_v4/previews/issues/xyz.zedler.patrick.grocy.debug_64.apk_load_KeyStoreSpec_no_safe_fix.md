<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the KeyStore use in load

**Repository:** `patzly/grocy-android`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `X509KeyStoreFile.load` in `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java`.

The reported order violation is caused by X509KeyStoreFile.load(boolean) assigning the result of KeyStore.getInstance("BKS") to the keyStore field and then invoking keyStore.load(null, null) followed by keyStore.load(is, password.toCharArray()) on that same field. KeyStoreSpec permits Get followed by one Load before its read/write repetitions, not a second Load.

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
