<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in sha1

**Repository:** `orgzly-revived/orgzly-android-revived`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `MiscUtils.sha1` in `app/src/main/java/com/orgzly/android/util/MiscUtils.java`.

MiscUtils.sha1 calls java.security.MessageDigest.getInstance("SHA-1"), which violates MessageDigestSpec's required algorithm allow-list. The factory target is the governed java.security.MessageDigest API, and the source ordering otherwise conforms to the update-then-digest branch.

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
