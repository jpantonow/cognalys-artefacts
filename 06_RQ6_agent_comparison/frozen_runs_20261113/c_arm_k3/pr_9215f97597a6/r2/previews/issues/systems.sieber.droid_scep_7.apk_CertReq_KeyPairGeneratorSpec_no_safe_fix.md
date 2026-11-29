<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the KeyPairGenerator use in CertReq

**Repository:** `schorschii/Droid_SCEP`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `ScepClient.CertReq` in `app/src/main/java/systems/sieber/droid_scep/ScepClient.java`.

The RSA generator is initialized with the measured integer value 8192, outside the rule's allowed values of 3072 and 4096. The same call accepts manual and managed inputs without a size check; the manual choices also include 1024 and 2048. This establishes the constraint violation, not a provider exception or compromise.

I have not opened a pull request because every version I wrote changed what the app does in a case it handles today; in the last one, a user selects 8192 for a new manual enrollment, or a managed configuration requests it with no enrollment pending. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
