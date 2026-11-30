<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# md5Hash uses MD5 instead of approved digest algorithms

**Repository:** `Crustack/NotallyX`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `IOExtensionsKt.md5Hash` in `app/src/main/java/com/philkes/notallyx/utils/IOExtensions.kt`.

I found that `InputStream.md5Hash` calls `MessageDigest` with `"MD5"`. The digest rule expects SHA-256, SHA-384, or SHA-512 instead.

I didn't open a pull request because changing this method changes its digest output, and renaming or migrating its callers needs maintainer approval and contract review. Can you confirm whether `md5Hash` output is relied on by persisted, exported, transmitted, or external comparisons, and authorize a renamed SHA-256 API and caller migration if it is not? If the current behavior is intentional, this issue can simply be closed.

Otherwise I'm happy to prepare a migration to a correctly named SHA-256 API after you confirm the expected compatibility behavior.

Thanks!
