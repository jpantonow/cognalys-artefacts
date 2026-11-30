<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `vitorpamplona/amethyst`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `SecretEncryption.encrypt` in `commons/src/androidMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.android.kt`.

> the Cipher was initialised again after it completed an operation, which the rule does not accept

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
