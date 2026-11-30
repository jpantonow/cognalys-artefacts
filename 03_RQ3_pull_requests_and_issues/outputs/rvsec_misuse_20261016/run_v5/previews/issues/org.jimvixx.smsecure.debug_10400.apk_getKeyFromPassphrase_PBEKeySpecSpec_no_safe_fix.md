<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the PBEKeySpec use in getKeyFromPassphrase

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `MasterSecretUtil.getKeyFromPassphrase` in `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java`.

The reported PBEKeySpec construction resolves to javax.crypto.spec.PBEKeySpec(char[], byte[], int), which PBEKeySpecSpec explicitly forbids; jointly, the same derivation acquires SecretKeyFactory with the literal PBEWITHSHA1AND128BITAES-CBC-BC, outside SecretKeyFactorySpec's allowlist.

I have not opened a pull request because every version I wrote changed what the app does in a case it handles today. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
