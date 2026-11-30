<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SSLContext use in createSslContext

**Repository:** `mouse233/localsend-kotlin`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `TlsIdentity.createSslContext` in `app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt`.

In the null expected-peer-fingerprint branch, `trustManagerFor` selects the application-defined `AcceptAnyTrustManager`, and `createSslContext` passes it in the TrustManager array to `SSLContext.init` rather than passing a TrustManagerFactory-produced manager. Its trust-check methods return without validating presented certificate chains (`tls-custom-trust-manager`, `tls-default-acceptance`, `tls-runtime-manager-observation`).

I have not opened a pull request because every version I wrote changed what the app does in a case it handles today. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
