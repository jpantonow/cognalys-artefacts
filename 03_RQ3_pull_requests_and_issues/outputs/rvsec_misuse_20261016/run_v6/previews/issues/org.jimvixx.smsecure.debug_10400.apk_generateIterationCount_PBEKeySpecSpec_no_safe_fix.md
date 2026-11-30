<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the PBEKeySpec use in generateIterationCount

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `MasterSecretUtil.generateIterationCount` in `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java`.

The benchmark constructs PBEKeySpec with the expressly forbidden three-argument overload. Its jointly reported SecretKeyFactory call also uses PBEWITHSHA1AND128BITAES-CBC-BC, which is outside that rule's allowlist [C1, SRC-001, SPEC-001, SPEC-002].

I have not opened a pull request because the fix would change values the app has already stored, so existing data (for example saved hashes or encrypted values) would stop matching. Would you accept a change that keeps reading values stored the old way and writes new ones the new way?

If so, I can prepare that migration and send it for review.

Thanks!
