<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the Mac use in getMacBody

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `MasterCipher.getMacBody` in `app/src/main/java/org/jimvixx/smsecure/crypto/MasterCipher.java`.

The dynamic analysis observed this violation while the app ran: the observed call sequence is not one MacSpec accepts, after a creation the specification refused.

I have not opened a pull request because the fix would change values the app has already stored, so existing data (for example saved hashes or encrypted values) would stop matching; and the value is fixed by a protocol or another component the code has to work with; and I could not find a change that keeps the current behaviour intact. Would you accept a change that keeps reading values stored the old way and writes new ones the new way?

If so, I can prepare that migration and send it for review.

Thanks!
