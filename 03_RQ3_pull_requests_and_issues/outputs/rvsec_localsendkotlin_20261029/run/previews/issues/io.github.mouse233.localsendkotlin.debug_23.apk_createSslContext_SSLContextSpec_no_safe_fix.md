<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SSLContext use in createSslContext

**Repository:** `mouse233/localsend-kotlin`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `TlsIdentity.createSslContext` in `app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt`.

CreateSslContext initializes SSLContext with a TrustManager[] containing application-defined managers selected by trustManagerFor, not a TrustManagerFactory-produced manager. In the null-fingerprint branch that manager is AcceptAnyTrustManager, which performs no certificate-chain validation. [tls-claim-001, tls-claim-003, tls-claim-004].

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
