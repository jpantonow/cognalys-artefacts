<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the Cipher use in encrypt

**Repository:** `vitorpamplona/amethyst`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `SecretEncryption.encrypt` in `commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt`.

The JVM implementation retains a javax.crypto.Cipher in a per-thread ThreadLocal. encrypt and decrypt each retrieve that retained object, call init, and complete doFinal; a later operation on the same thread consequently calls Init after a prior finalization on the same tracked Cipher. That violates the verified CrySL ORDER expression, which permits Init events only before its modeled finalization sequence [CLM-001; SRC-001; SPEC-001].

I have not opened a pull request because the key is built into the app and the data it opens ships with the app too, so no change inside the app removes the secret without breaking that data. Is keeping this value inside the app intended, or would moving it out of the app (for example behind a server you control) be an option?

If the value can move, I can help with the app side of that change.

Thanks!
