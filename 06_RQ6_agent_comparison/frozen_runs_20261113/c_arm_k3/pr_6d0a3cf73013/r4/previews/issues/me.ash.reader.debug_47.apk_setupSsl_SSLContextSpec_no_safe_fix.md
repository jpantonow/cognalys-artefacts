<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SSLContext use in setupSsl

**Repository:** `Ashinch/ReadYou`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `setupSsl` in `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt`.

On the default trust-all path, SSLContext.init receives an array containing an application-defined accept-all trust manager rather than a factory-generated trust-manager array.

I have not opened a pull request because every version I wrote changed what the app does in a case it handles today; in the last one, a user loads a feed through the injected client whose certificate is untrusted or whose hostname does not match. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
