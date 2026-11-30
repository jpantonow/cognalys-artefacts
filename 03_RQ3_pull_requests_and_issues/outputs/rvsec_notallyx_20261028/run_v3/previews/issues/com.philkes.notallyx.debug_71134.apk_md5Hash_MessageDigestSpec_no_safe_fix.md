<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in md5Hash

**Repository:** `Crustack/NotallyX`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `IOExtensionsKt.md5Hash` in `app/src/main/java/com/philkes/notallyx/utils/IOExtensions.kt`.

InputStream.md5Hash constructs java.security.MessageDigest with the literal "MD5", which violates the reported MessageDigestSpec constraint requiring SHA-256, SHA-384, or SHA-512.

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
