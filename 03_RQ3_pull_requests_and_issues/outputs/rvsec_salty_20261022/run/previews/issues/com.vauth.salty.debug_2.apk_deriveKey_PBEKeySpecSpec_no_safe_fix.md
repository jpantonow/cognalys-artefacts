<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the PBEKeySpec use in deriveKey

**Repository:** `vauth/salty-app`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `HashUtils.deriveKey` in `app/src/main/java/com/vauth/salty/utils/HashUtils.kt`.

The second argument to the four-argument javax.crypto.spec.PBEKeySpec construction is combinedSalt, assembled from BuildConfig.APP_SALT and userSalt rather than created from a randomized salt source. Separately, the same local PBEKeySpec is not cleared with clearPassword() after generateSecret(), violating the rule's terminal lifecycle requirement.

I have not opened a pull request because the key is built into the app and the data it opens ships with the app too, so no change inside the app removes the secret without breaking that data. Is keeping this value inside the app intended, or would moving it out of the app (for example behind a server you control) be an option?

If the value can move, I can help with the app side of that change.

Thanks!
