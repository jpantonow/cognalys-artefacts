<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use TLS for regular-node HTTP clients

**Repository:** `session-foundation/session-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `63bfe4a50889` |
| Solution revision | `7bb0ae8abe` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success_app_module_only` |
| Commit | `3dc2153dd17508cf75cbd8850b95020831bbb10b` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 63bfe4a50889
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `HttpClientsKt.createRegularNodeOkHttpClient` in `app/src/main/java/org/thoughtcrime/securesms/api/http/HttpClients.kt`.

I found that the regular-node HTTP client creates its `SSLContext` with the `"SSL"` selector. That selector is not an accepted value for this context; the allowed selectors include `TLS`, `TLSv1.2`, and `TLSv1.3`.

I changed the selector to `"TLS"` without altering the client factory or its connection configuration. I also added a regression test that builds the client and verifies its socket factory enables a TLS protocol without enabling `SSL`; this keeps the intended TLS negotiation behavior covered.

`SSLContextSpec` is the name of the specific usage rule that was checked.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] The patched module compiles successfully (`:app:compileFdroidDebugSources`); the full multi-module build was not completed in this environment

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on static analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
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

#### `app/src/test/java/org/thoughtcrime/securesms/api/http/HttpClientsTlsSelectorTest.kt` — `HttpClientsTlsSelectorTest`

````kotlin
package org.thoughtcrime.securesms.api.http

import javax.net.ssl.SSLSocket
import org.junit.Assert.assertTrue
import org.junit.Test

class HttpClientsTlsSelectorTest {
  @Test
  fun regularNodeClientCreatesTlsCapableSocketsWithoutSslProtocol() {
    val client = createRegularNodeOkHttpClient().build()
    val socket = client.sslSocketFactory.createSocket() as SSLSocket

    try {
      assertTrue(
        "Regular-node TLS sockets must enable a TLS protocol",
        socket.enabledProtocols.any { it.startsWith("TLS") }
      )
      assertTrue(
        "Regular-node TLS sockets must not enable the obsolete SSL protocol",
        socket.enabledProtocols.none { it.equals("SSL", ignoreCase = true) }
      )
    } finally {
      socket.close()
    }
  }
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
diff --git a/app/src/test/java/org/thoughtcrime/securesms/api/http/HttpClientsTlsSelectorTest.kt b/app/src/test/java/org/thoughtcrime/securesms/api/http/HttpClientsTlsSelectorTest.kt
new file mode 100644
index 0000000..dbb1b6c
--- /dev/null
+++ b/app/src/test/java/org/thoughtcrime/securesms/api/http/HttpClientsTlsSelectorTest.kt
@@ -0,0 +1,26 @@
+package org.thoughtcrime.securesms.api.http
+
+import javax.net.ssl.SSLSocket
+import org.junit.Assert.assertTrue
+import org.junit.Test
+
+class HttpClientsTlsSelectorTest {
+  @Test
+  fun regularNodeClientCreatesTlsCapableSocketsWithoutSslProtocol() {
+    val client = createRegularNodeOkHttpClient().build()
+    val socket = client.sslSocketFactory.createSocket() as SSLSocket
+
+    try {
+      assertTrue(
+        "Regular-node TLS sockets must enable a TLS protocol",
+        socket.enabledProtocols.any { it.startsWith("TLS") }
+      )
+      assertTrue(
+        "Regular-node TLS sockets must not enable the obsolete SSL protocol",
+        socket.enabledProtocols.none { it.equals("SSL", ignoreCase = true) }
+      )
+    } finally {
+      socket.close()
+    }
+  }
+}
````
