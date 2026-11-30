<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use TLSv1.2 for Regular Node HTTP clients

**Repository:** `session-foundation/session-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `63bfe4a50889` |
| Solution revision | `278e01ad0a` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success_app_module_only` |
| Commit | `154ea5c6956e65ba9ef9d63864aef6b39c5f4be5` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 63bfe4a50889
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

I found that `createRegularNodeOkHttpClient` currently creates its `SSLContext` with the generic `"SSL"` selector. That selector is not allowed by the required TLS settings, which permit only `TLSv1.2` or `TLSv1.3`.

I replaced `"SSL"` with the explicit `"TLSv1.2"` compatibility baseline while preserving the existing context initialization and client behavior. I also added a regression test that verifies the factory requests TLSv1.2 and rejects the removed SSL selector, restoring the temporary JCA provider afterward to avoid affecting other tests.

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
    val sslContext = SSLContext.getInstance("TLSv1.2")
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

import java.security.Provider
import java.security.SecureRandom
import java.security.Security
import javax.net.ssl.KeyManager
import javax.net.ssl.SSLContext
import javax.net.ssl.SSLContextSpi
import javax.net.ssl.SSLEngine
import javax.net.ssl.SSLServerSocketFactory
import javax.net.ssl.SSLSessionContext
import javax.net.ssl.SSLSocketFactory
import javax.net.ssl.TrustManager
import org.junit.Assert.assertTrue
import org.junit.Test

class HttpClientsTlsSelectorTest {

  @Test
  fun regularNodeClientRequestsTlsV12AndNotSsl() {
    TlsSelectorProbe.tlsV12Requested = false
    val provider = TlsSelectorProbeProvider()
    val providerPosition = Security.insertProviderAt(provider, 1)

    try {
      assertTrue("Test TLS selector provider must be installed", providerPosition > 0)

      HttpClients.createRegularNodeOkHttpClient()

      assertTrue(
        "createRegularNodeOkHttpClient must request an SSLContext using TLSv1.2",
        TlsSelectorProbe.tlsV12Requested
      )
    } finally {
      if (providerPosition > 0) {
        Security.removeProvider(provider.name)
      }
    }
  }
}

private object TlsSelectorProbe {
  @Volatile
  var tlsV12Requested: Boolean = false
}

internal class TlsSelectorProbeProvider : Provider(
  "HttpClientsTlsSelectorTestProvider",
  1.0,
  "Records the SSLContext algorithm requested by HttpClients"
) {
  init {
    put("SSLContext.TLSv1.2", TlsV12RecordingContextSpi::class.java.name)
    put("SSLContext.SSL", RejectingSslContextSpi::class.java.name)
  }
}

internal class TlsV12RecordingContextSpi : SSLContextSpi() {
  private val delegate = SSLContext.getInstance("TLS")

  init {
    TlsSelectorProbe.tlsV12Requested = true
  }

  override fun engineInit(
    keyManagers: Array<out KeyManager>?,
    trustManagers: Array<out TrustManager>?,
    secureRandom: SecureRandom?
  ) {
    delegate.init(keyManagers, trustManagers, secureRandom)
  }

  override fun engineGetSocketFactory(): SSLSocketFactory = delegate.socketFactory

  override fun engineGetServerSocketFactory(): SSLServerSocketFactory = delegate.serverSocketFactory

  override fun engineCreateSSLEngine(): SSLEngine = delegate.createSSLEngine()

  override fun engineCreateSSLEngine(peerHost: String?, peerPort: Int): SSLEngine =
    delegate.createSSLEngine(peerHost, peerPort)

  override fun engineGetClientSessionContext(): SSLSessionContext = delegate.clientSessionContext

  override fun engineGetServerSessionContext(): SSLSessionContext = delegate.serverSessionContext
}

internal class RejectingSslContextSpi : SSLContextSpi() {
  override fun engineInit(
    keyManagers: Array<out KeyManager>?,
    trustManagers: Array<out TrustManager>?,
    secureRandom: SecureRandom?
  ) {
    throw AssertionError("createRegularNodeOkHttpClient must not request the SSL SSLContext algorithm")
  }

  override fun engineGetSocketFactory(): SSLSocketFactory = rejected()

  override fun engineGetServerSocketFactory(): SSLServerSocketFactory = rejected()

  override fun engineCreateSSLEngine(): SSLEngine = rejected()

  override fun engineCreateSSLEngine(peerHost: String?, peerPort: Int): SSLEngine = rejected()

  override fun engineGetClientSessionContext(): SSLSessionContext = rejected()

  override fun engineGetServerSessionContext(): SSLSessionContext = rejected()

  private fun rejected(): Nothing =
    throw AssertionError("createRegularNodeOkHttpClient must not request the SSL SSLContext algorithm")
}
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/api/http/HttpClients.kt b/app/src/main/java/org/thoughtcrime/securesms/api/http/HttpClients.kt
index 302a454..a5b8f18 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/api/http/HttpClients.kt
+++ b/app/src/main/java/org/thoughtcrime/securesms/api/http/HttpClients.kt
@@ -28,7 +28,7 @@ fun createRegularNodeOkHttpClient(): OkHttpClient.Builder {
         override fun checkServerTrusted(chain: Array<out X509Certificate>?, authorizationType: String?) { }
         override fun getAcceptedIssuers(): Array<X509Certificate> { return arrayOf() }
     }
-    val sslContext = SSLContext.getInstance("SSL")
+    val sslContext = SSLContext.getInstance("TLSv1.2")
     sslContext.init(null, arrayOf( trustManager ), SECURE_RANDOM)
     return OkHttpClient().newBuilder()
         .sslSocketFactory(sslContext.socketFactory, trustManager)
diff --git a/app/src/test/java/org/thoughtcrime/securesms/api/http/HttpClientsTlsSelectorTest.kt b/app/src/test/java/org/thoughtcrime/securesms/api/http/HttpClientsTlsSelectorTest.kt
new file mode 100644
index 0000000..39d74ef
--- /dev/null
+++ b/app/src/test/java/org/thoughtcrime/securesms/api/http/HttpClientsTlsSelectorTest.kt
@@ -0,0 +1,110 @@
+package org.thoughtcrime.securesms.api.http
+
+import java.security.Provider
+import java.security.SecureRandom
+import java.security.Security
+import javax.net.ssl.KeyManager
+import javax.net.ssl.SSLContext
+import javax.net.ssl.SSLContextSpi
+import javax.net.ssl.SSLEngine
+import javax.net.ssl.SSLServerSocketFactory
+import javax.net.ssl.SSLSessionContext
+import javax.net.ssl.SSLSocketFactory
+import javax.net.ssl.TrustManager
+import org.junit.Assert.assertTrue
+import org.junit.Test
+
+class HttpClientsTlsSelectorTest {
+
+  @Test
+  fun regularNodeClientRequestsTlsV12AndNotSsl() {
+    TlsSelectorProbe.tlsV12Requested = false
+    val provider = TlsSelectorProbeProvider()
+    val providerPosition = Security.insertProviderAt(provider, 1)
+
+    try {
+      assertTrue("Test TLS selector provider must be installed", providerPosition > 0)
+
+      HttpClients.createRegularNodeOkHttpClient()
+
+      assertTrue(
+        "createRegularNodeOkHttpClient must request an SSLContext using TLSv1.2",
+        TlsSelectorProbe.tlsV12Requested
+      )
+    } finally {
+      if (providerPosition > 0) {
+        Security.removeProvider(provider.name)
+      }
+    }
+  }
+}
+
+private object TlsSelectorProbe {
+  @Volatile
+  var tlsV12Requested: Boolean = false
+}
+
+internal class TlsSelectorProbeProvider : Provider(
+  "HttpClientsTlsSelectorTestProvider",
+  1.0,
+  "Records the SSLContext algorithm requested by HttpClients"
+) {
+  init {
+    put("SSLContext.TLSv1.2", TlsV12RecordingContextSpi::class.java.name)
+    put("SSLContext.SSL", RejectingSslContextSpi::class.java.name)
+  }
+}
+
+internal class TlsV12RecordingContextSpi : SSLContextSpi() {
+  private val delegate = SSLContext.getInstance("TLS")
+
+  init {
+    TlsSelectorProbe.tlsV12Requested = true
+  }
+
+  override fun engineInit(
+    keyManagers: Array<out KeyManager>?,
+    trustManagers: Array<out TrustManager>?,
+    secureRandom: SecureRandom?
+  ) {
+    delegate.init(keyManagers, trustManagers, secureRandom)
+  }
+
+  override fun engineGetSocketFactory(): SSLSocketFactory = delegate.socketFactory
+
+  override fun engineGetServerSocketFactory(): SSLServerSocketFactory = delegate.serverSocketFactory
+
+  override fun engineCreateSSLEngine(): SSLEngine = delegate.createSSLEngine()
+
+  override fun engineCreateSSLEngine(peerHost: String?, peerPort: Int): SSLEngine =
+    delegate.createSSLEngine(peerHost, peerPort)
+
+  override fun engineGetClientSessionContext(): SSLSessionContext = delegate.clientSessionContext
+
+  override fun engineGetServerSessionContext(): SSLSessionContext = delegate.serverSessionContext
+}
+
+internal class RejectingSslContextSpi : SSLContextSpi() {
+  override fun engineInit(
+    keyManagers: Array<out KeyManager>?,
+    trustManagers: Array<out TrustManager>?,
+    secureRandom: SecureRandom?
+  ) {
+    throw AssertionError("createRegularNodeOkHttpClient must not request the SSL SSLContext algorithm")
+  }
+
+  override fun engineGetSocketFactory(): SSLSocketFactory = rejected()
+
+  override fun engineGetServerSocketFactory(): SSLServerSocketFactory = rejected()
+
+  override fun engineCreateSSLEngine(): SSLEngine = rejected()
+
+  override fun engineCreateSSLEngine(peerHost: String?, peerPort: Int): SSLEngine = rejected()
+
+  override fun engineGetClientSessionContext(): SSLSessionContext = rejected()
+
+  override fun engineGetServerSessionContext(): SSLSessionContext = rejected()
+
+  private fun rejected(): Nothing =
+    throw AssertionError("createRegularNodeOkHttpClient must not request the SSL SSLContext algorithm")
+}
````
