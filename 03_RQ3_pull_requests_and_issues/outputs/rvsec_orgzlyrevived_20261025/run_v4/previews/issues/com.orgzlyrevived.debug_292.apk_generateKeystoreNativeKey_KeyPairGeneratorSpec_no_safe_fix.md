<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the KeyPairGenerator use in generateKeystoreNativeKey

**Repository:** `orgzly-revived/orgzly-android-revived`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `SshKey.generateKeystoreNativeKey` in `app/src/main/java/com/orgzly/android/git/SshKey.kt`.

The dynamic analysis observed this violation while the app ran: no preparation of the AlgorithmParameterSpec given to KeyPairGenerator.initialize was observed.

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
