<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use TLS for the regular node HTTP client

**Repository:** `session-foundation/session-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `63bfe4a50889` |
| Solution revision | `c9c3bb365d` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success_app_module_only` |
| Commit | `51a9cc1b369c597fe3a4ae68240fd4aebbb5d71c` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 63bfe4a50889
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

I found that `createRegularNodeOkHttpClient` created its SSL context with the `SSL` selector while retaining its existing trust manager, socket factory, hostname verifier, and timeouts. `SSL` is not an accepted selector here; the allowed values are `TLS`, `TLSv1.2`, or `TLSv1.3`.

I changed the selector to `TLS`. This preserves protocol negotiation, including TLS 1.3, while leaving the trust manager, socket factory, hostname verifier, timeouts, and public factory name unchanged.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `SSLContextSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] The patched module compiles successfully (`:app:compileFdroidDebugSources`); the full multi-module build was not completed in this environment

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/thoughtcrime/securesms/api/http/HttpClients.kt` — `createRegularNodeOkHttpClient`

````kotlin
fun createRegularNodeOkHttpClient(): OkHttpClient.Builder {
    // Snode to snode communication uses self-signed certificates but clients can safely ignore this
    val trustManager = object : X509TrustManager {

        override fun checkClientTrusted(chain: Array<out X509Certificate>?, authorizationType: String?) { }
        override fun checkServerTrusted(chain: Array<out X509Certificate>?, authorizationType: String?) { }
        override fun getAcceptedIssuers(): Array<X509Certificate> { return arrayOf() }
    }
    val sslContext = SSLContext.getInstance("TLS")
    sslContext.init(null, arrayOf( trustManager ), SECURE_RANDOM)
    return OkHttpClient().newBuilder()
        .sslSocketFactory(sslContext.socketFactory, trustManager)
        .hostnameVerifier { _, _ -> true }
        .callTimeout(DEFAULT_TIMEOUT_SECONDS, TimeUnit.SECONDS)
        .connectTimeout(DEFAULT_TIMEOUT_SECONDS, TimeUnit.SECONDS)
        .readTimeout(DEFAULT_TIMEOUT_SECONDS, TimeUnit.SECONDS)
        .writeTimeout(DEFAULT_TIMEOUT_SECONDS, TimeUnit.SECONDS)
}
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/api/http/HttpClients.kt b/app/src/main/java/org/thoughtcrime/securesms/api/http/HttpClients.kt
index 302a454..21f7a31 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/api/http/HttpClients.kt
+++ b/app/src/main/java/org/thoughtcrime/securesms/api/http/HttpClients.kt
@@ -28,7 +28,7 @@ fun createRegularNodeOkHttpClient(): OkHttpClient.Builder {
         override fun checkServerTrusted(chain: Array<out X509Certificate>?, authorizationType: String?) { }
         override fun getAcceptedIssuers(): Array<X509Certificate> { return arrayOf() }
     }
-    val sslContext = SSLContext.getInstance("SSL")
+    val sslContext = SSLContext.getInstance("TLS")
     sslContext.init(null, arrayOf( trustManager ), SECURE_RANDOM)
     return OkHttpClient().newBuilder()
         .sslSocketFactory(sslContext.socketFactory, trustManager)
````
