<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `mouse233/localsend-kotlin`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `TlsIdentity.loadOrCreateKeyStore` in `app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt`.

> the observed call sequence is not one KeyPairSpec accepts and no construction of the key pair was observed

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
