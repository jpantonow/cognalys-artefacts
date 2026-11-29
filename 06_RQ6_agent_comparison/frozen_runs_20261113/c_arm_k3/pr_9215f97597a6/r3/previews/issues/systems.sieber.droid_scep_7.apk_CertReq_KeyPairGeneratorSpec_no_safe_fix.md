<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the KeyPairGenerator use in CertReq

**Repository:** `schorschii/Droid_SCEP`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `ScepClient.CertReq` in `app/src/main/java/systems/sieber/droid_scep/ScepClient.java`.

The RSA KeyPairGenerator receives the caller-supplied integer size without validation; 8192 reached initialize in a run, outside the rule’s {3072, 4096} constraint.

I have not opened a pull request because every version I wrote changed what the app does in a case it handles today; in the last one, a user selects 2048 or 8192 bits, or an existing managed configuration supplies either size, for a new certificate request: after the change, CertReq throws IllegalArgumentException before initializing the generator, so the request cannot proceed. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
