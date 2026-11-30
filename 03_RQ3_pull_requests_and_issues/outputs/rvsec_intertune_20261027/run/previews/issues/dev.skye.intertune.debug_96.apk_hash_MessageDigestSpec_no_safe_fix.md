<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in hash

**Repository:** `ItzSkyeYT/InterTune`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `WidgetStore.hash` in `app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt`.

WidgetStore.hash directly supplies literal "SHA-1" to java.security.MessageDigest.getInstance, while MessageDigestSpec requires SHA-256, SHA-384, or SHA-512 for the reported algorithm constraint. The resulting truncated hexadecimal digest is used in persisted artwork-file names, so changing the current derivation requires migration of existing names. [CLM-001, CLM-002, CLM-003].

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
