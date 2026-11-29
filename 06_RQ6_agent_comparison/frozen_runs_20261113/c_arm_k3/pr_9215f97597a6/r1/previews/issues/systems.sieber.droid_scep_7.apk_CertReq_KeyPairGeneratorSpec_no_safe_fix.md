<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the KeyPairGenerator use in CertReq

**Repository:** `schorschii/Droid_SCEP`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `ScepClient.CertReq` in `app/src/main/java/systems/sieber/droid_scep/ScepClient.java`.

The RSA KeyPairGenerator is initialized with a measured 8192-bit argument, outside the rule's permitted 3072- and 4096-bit values. The same constraint also excludes selectable 1024- and 2048-bit values. The reported Get → Init → Gen order is satisfied.

I have not opened a pull request because every version I wrote changed what the app does in a case it handles today; in the last one, a manual-enrollment user wants to select a previously offered 2048- or 8192-bit RSA key: after the change, neither size is offered; a saved selection is displayed as unavailable. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
