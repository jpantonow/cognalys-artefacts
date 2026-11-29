<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Possible SSLContext issue in ClientCerts_androidKt.tlsContext

**Repository:** `Giton22/kyllene`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `tlsContext` in `shared/core/src/androidMain/kotlin/dev/hermeskotlin/core/gateway/ClientCerts.android.kt`.

While reviewing a reported SSLContext finding in ClientCerts_androidKt.tlsContext, the analysis confirmed the reported condition but found that it needs no change, and separately the source does appear to break another requirement the same specification states: The SSLContext.getInstance protocol argument is TLSv1.2 or TLSv1.3. The source passes the literal "TLS", which is outside the CrySL whitelist. This does not establish which protocols a connection enables or negotiates.

I have not opened a pull request because this is not the condition that was originally reported, and I would rather check with you before changing anything. Does this reflect the intended behaviour, or would you like me to prepare a patch for it?

If you would like a change here, I can prepare one and validate that the project still builds.

Thanks!
