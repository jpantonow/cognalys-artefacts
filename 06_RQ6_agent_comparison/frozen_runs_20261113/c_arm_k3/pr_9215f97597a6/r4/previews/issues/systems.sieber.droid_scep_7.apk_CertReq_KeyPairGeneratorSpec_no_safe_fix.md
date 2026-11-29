<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the KeyPairGenerator use in CertReq

**Repository:** `schorschii/Droid_SCEP`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `ScepClient.CertReq` in `app/src/main/java/systems/sieber/droid_scep/ScepClient.java`.

In the run, `KeyPairGenerator.initialize(int)` received 8192 bits for RSA, which RVSec reported as an invalid key size. The shared method does not validate the size supplied by the caller, and the manual selector offers sizes other than 3072 and 4096 bits.

I didn't open a pull request because every version I wrote changed behavior the app supports today. My last version limited the manual selector to 3072 and 4096 bits; even if 8192 were restored, a user who switched away could not select it again. Is there a constraint I'm missing, and would you be open to a change here?

With your answer, I can prepare a change and send it for review.

Thanks!
