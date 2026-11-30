<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the Cipher use in encrypt

**Repository:** `ELowry/DNSToggle`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `EncryptionManager.encrypt` in `app/src/main/java/com/ericlowry/dnstoggle/util/EncryptionManager.kt`.

Cipher.init received a key for which the monitor observed no admitted producer; the actual runtime branch is unknown. Independently, getKey can supply a fixed all-zero AES key when AndroidKeyStore is unavailable. The joint KeyStore finding is caused by loading and reading with getEntry without the getKey event required by its rule; that read sequence is non-security usage. [C1, C2, C5; RUN-001, SRC-001, SPEC-001, SPEC-002].

I have not opened a pull request because every version I wrote changed what the app does in a case it handles today. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
