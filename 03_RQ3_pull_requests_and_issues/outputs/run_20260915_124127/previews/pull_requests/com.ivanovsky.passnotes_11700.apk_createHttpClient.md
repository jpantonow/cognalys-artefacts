<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Fix createHttpClient

**Repository:** `aivanovski/kpassnotes`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `ecccf29c6686` |
| Solution revision | `97bf6da120` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success_app_module_only` |
| Commit | `928ced2e88e11176977e65aef1ee501266f33e5b` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding ecccf29c6686
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## What does this implement/fix?

| Property | Value |
|---|---|
| Method | `createHttpClient` |
| Class | `com.ivanovsky.passnotes.data.repository.file.webdav.HttpClientFactory` |
| File | `app/src/main/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactory.kt` |
| Specification | `SSLContextSpec` |
| Analysis tool | `ape` |

## Summary

### Observed dynamic-analysis failure

The dynamic-analysis run by `ape` reported (`SSLContextSpec`) while exercising `com.ivanovsky.passnotes.data.repository.file.webdav.HttpClientFactory.createHttpClient`:

> expecting one of {TLSv1.2, TLSv1.3} but found TLS.

### Root cause

The DEBUG and UNSECURE branch invokes javax.net.ssl.SSLContext.getInstance("TLS"), which violates SSLContextSpec's reported constraint requiring the requested protocol argument to be exactly "TLSv1.2" or "TLSv1.3".

### Correction strategy

Retain the provider-selected generic SSLContext("TLS") and filter only explicit legacy protocol names from the provider's enabled protocol set on each derived connection/socket. Do not construct a TLSv1.2/TLSv1.3 closed allowlist; retain unknown future TLS protocol names and fail closed on an empty acceptable set.

### Coordinated changes

- `app/src/main/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactory.kt`: Preserves the generic TLS SSLContext and immediate initialization, then filters each provider-created SSL socket's already-enabled protocols. SSL variants and TLSv1/TLSv1.0/TLSv1.1 are removed, TLSv1.2/TLSv1.3 and future protocol names remain when provider-enabled, and an empty result throws before a socket can be returned. The internal helper is callable by the coordinated unit tests without reflection.
- `app/src/test/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactoryTest.kt`: Adds direct unit coverage for the coordinated internal helper: legacy SSL and TLS protocol names are removed, provider-enabled TLSv1.2 and TLSv1.3 remain, a future TLS name remains, and an all-legacy input throws IllegalStateException rather than permitting socket configuration.

### Verification included

- In app/src/test/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactoryTest.kt, verify legacy SSL and TLSv1/TLSv1.0/TLSv1.1 protocol names are removed.
- Verify TLSv1.2, TLSv1.3, and an unknown future TLS protocol name remain when provider-enabled.
- Verify filtering fails closed with IllegalStateException when every enabled protocol is legacy.
- Verify SSL protocol variants, TLSv1, TLSv1.0, and TLSv1.1 are removed from provider-enabled protocol input.
- Verify TLSv1.2 and TLSv1.3 remain when provider-enabled.
- Verify an unknown future TLS protocol remains enabled.
- Verify filtering fails closed with IllegalStateException when only removed legacy protocols are supplied.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] The patched module compiles successfully (`:app:compileAutomationDebugKotlin`); the full multi-module build was not completed in this environment
- [ ] Confirmed by a project maintainer

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving static analysis of Android apps.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `app/src/main/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactory.kt` — `HttpClientFactory.createHttpClient and protocol-filtering SSLSocketFactory/helper`

````kotlin
package com.ivanovsky.passnotes.data.repository.file.webdav

import android.annotation.SuppressLint
import com.ivanovsky.passnotes.BuildConfig
import java.net.InetAddress
import java.net.Socket
import java.security.SecureRandom
import java.security.cert.X509Certificate
import javax.net.ssl.SSLContext
import javax.net.ssl.SSLSocket
import javax.net.ssl.SSLSocketFactory
import javax.net.ssl.X509TrustManager
import okhttp3.OkHttp
import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import timber.log.Timber

object HttpClientFactory {

    fun createHttpClient(type: HttpClientType): OkHttpClient {
        val builder = OkHttpClient.Builder()

        val interceptor = HttpLoggingInterceptor {
            Timber.tag(OkHttp::class.java.simpleName).d(it)
        }.apply {
            setLevel(HttpLoggingInterceptor.Level.BASIC)
        }

        builder.addInterceptor(interceptor)

        if (BuildConfig.DEBUG && type == HttpClientType.UNSECURE) {
            Timber.w("--------------------------------------------")
            Timber.w("--                                        --")
            Timber.w("--                                        --")
            Timber.w("-- SSL Certificate validation is disabled --")
            Timber.w("--                                        --")
            Timber.w("--                                        --")
            Timber.w("--------------------------------------------")

            val unsecuredTrustManager = createUnsecuredTrustManager()
            val sslContext = SSLContext.getInstance("TLS")
            sslContext.init(null, arrayOf(unsecuredTrustManager), SecureRandom())

            val protocolFilteringSocketFactory = ProtocolFilteringSslSocketFactory(sslContext.socketFactory)
            builder.sslSocketFactory(protocolFilteringSocketFactory, unsecuredTrustManager)
            builder.hostnameVerifier { _, _ -> true }
        }

        return builder.build()
    }

    internal fun filterEnabledProtocols(enabledProtocols: Array<String>): Array<String> {
        val filteredProtocols = enabledProtocols.filterNot { protocol ->
            protocol.startsWith("SSL", ignoreCase = true) ||
                protocol.equals("TLSv1", ignoreCase = true) ||
                protocol.equals("TLSv1.0", ignoreCase = true) ||
                protocol.equals("TLSv1.1", ignoreCase = true)
        }

        check(filteredProtocols.isNotEmpty()) {
            "No acceptable TLS protocols are enabled by the SSL socket provider"
        }

        return filteredProtocols.toTypedArray()
    }

    @SuppressLint("CustomX509TrustManager")
    private fun createUnsecuredTrustManager(): X509TrustManager {
        return object : X509TrustManager {
            @SuppressLint("TrustAllX509TrustManager")
            override fun checkClientTrusted(
                chain: Array<out X509Certificate>?,
                authType: String?
            ) {
            }

            @SuppressLint("TrustAllX509TrustManager")
            override fun checkServerTrusted(
                chain: Array<out X509Certificate>?,
                authType: String?
            ) {
            }

            override fun getAcceptedIssuers(): Array<X509Certificate> {
                return arrayOf()
            }
        }
    }

    private class ProtocolFilteringSslSocketFactory(
        private val delegate: SSLSocketFactory
    ) : SSLSocketFactory() {

        override fun getDefaultCipherSuites(): Array<String> {
            return delegate.defaultCipherSuites
        }

        override fun getSupportedCipherSuites(): Array<String> {
            return delegate.supportedCipherSuites
        }

        override fun createSocket(): Socket {
            return configure(delegate.createSocket())
        }

        override fun createSocket(host: String, port: Int): Socket {
            return configure(delegate.createSocket(host, port))
        }

        override fun createSocket(host: String, port: Int, localHost: InetAddress, localPort: Int): Socket {
            return configure(delegate.createSocket(host, port, localHost, localPort))
        }

        override fun createSocket(host: InetAddress, port: Int): Socket {
            return configure(delegate.createSocket(host, port))
        }

        override fun createSocket(
            address: InetAddress,
            port: Int,
            localAddress: InetAddress,
            localPort: Int
        ): Socket {
            return configure(delegate.createSocket(address, port, localAddress, localPort))
        }

        override fun createSocket(socket: Socket, host: String, port: Int, autoClose: Boolean): Socket {
            return configure(delegate.createSocket(socket, host, port, autoClose))
        }

        private fun configure(socket: Socket): Socket {
            try {
                val sslSocket = socket as? SSLSocket
                    ?: throw IllegalStateException("SSL socket factory returned a non-SSL socket")
                sslSocket.enabledProtocols = filterEnabledProtocols(sslSocket.enabledProtocols)
                return sslSocket
            } catch (exception: Exception) {
                try {
                    socket.close()
                } catch (_: Exception) {
                }
                throw exception
            }
        }
    }
}
````

#### `app/src/test/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactoryTest.kt` — `HttpClientFactory protocol-filtering unit tests`

````kotlin
package com.ivanovsky.passnotes.data.repository.file.webdav

import org.junit.Assert.assertEquals
import org.junit.Test

class HttpClientFactoryTest {

    @Test
    fun `filterEnabledProtocols removes SSL and legacy TLS protocols while retaining TLSv1 2 and TLSv1 3`() {
        val filteredProtocols = HttpClientFactory.filterEnabledProtocols(
            arrayOf(
                "SSL",
                "SSLv2",
                "SSLv2Hello",
                "SSLv3",
                "TLSv1",
                "TLSv1.0",
                "TLSv1.1",
                "TLSv1.2",
                "TLSv1.3"
            )
        )

        assertEquals(listOf("TLSv1.2", "TLSv1.3"), filteredProtocols.toList())
    }

    @Test
    fun `filterEnabledProtocols retains an unknown future TLS protocol`() {
        val filteredProtocols = HttpClientFactory.filterEnabledProtocols(
            arrayOf("TLSv1.4")
        )

        assertEquals(listOf("TLSv1.4"), filteredProtocols.toList())
    }

    @Test(expected = IllegalStateException::class)
    fun `filterEnabledProtocols fails closed when only legacy protocols are enabled`() {
        HttpClientFactory.filterEnabledProtocols(
            arrayOf(
                "SSL",
                "SSLv2",
                "SSLv2Hello",
                "SSLv3",
                "TLSv1",
                "TLSv1.0",
                "TLSv1.1"
            )
        )
    }
}
````

### Unified diff

````diff
diff --git a/app/src/main/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactory.kt b/app/src/main/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactory.kt
index fdc3802..f245a22 100644
--- a/app/src/main/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactory.kt
+++ b/app/src/main/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactory.kt
@@ -2,9 +2,13 @@ package com.ivanovsky.passnotes.data.repository.file.webdav
 
 import android.annotation.SuppressLint
 import com.ivanovsky.passnotes.BuildConfig
+import java.net.InetAddress
+import java.net.Socket
 import java.security.SecureRandom
 import java.security.cert.X509Certificate
 import javax.net.ssl.SSLContext
+import javax.net.ssl.SSLSocket
+import javax.net.ssl.SSLSocketFactory
 import javax.net.ssl.X509TrustManager
 import okhttp3.OkHttp
 import okhttp3.OkHttpClient
@@ -37,13 +41,29 @@ object HttpClientFactory {
             val sslContext = SSLContext.getInstance("TLS")
             sslContext.init(null, arrayOf(unsecuredTrustManager), SecureRandom())
 
-            builder.sslSocketFactory(sslContext.socketFactory, unsecuredTrustManager)
+            val protocolFilteringSocketFactory = ProtocolFilteringSslSocketFactory(sslContext.socketFactory)
+            builder.sslSocketFactory(protocolFilteringSocketFactory, unsecuredTrustManager)
             builder.hostnameVerifier { _, _ -> true }
         }
 
         return builder.build()
     }
 
+    internal fun filterEnabledProtocols(enabledProtocols: Array<String>): Array<String> {
+        val filteredProtocols = enabledProtocols.filterNot { protocol ->
+            protocol.startsWith("SSL", ignoreCase = true) ||
+                protocol.equals("TLSv1", ignoreCase = true) ||
+                protocol.equals("TLSv1.0", ignoreCase = true) ||
+                protocol.equals("TLSv1.1", ignoreCase = true)
+        }
+
+        check(filteredProtocols.isNotEmpty()) {
+            "No acceptable TLS protocols are enabled by the SSL socket provider"
+        }
+
+        return filteredProtocols.toTypedArray()
+    }
+
     @SuppressLint("CustomX509TrustManager")
     private fun createUnsecuredTrustManager(): X509TrustManager {
         return object : X509TrustManager {
@@ -66,4 +86,61 @@ object HttpClientFactory {
             }
         }
     }
+
+    private class ProtocolFilteringSslSocketFactory(
+        private val delegate: SSLSocketFactory
+    ) : SSLSocketFactory() {
+
+        override fun getDefaultCipherSuites(): Array<String> {
+            return delegate.defaultCipherSuites
+        }
+
+        override fun getSupportedCipherSuites(): Array<String> {
+            return delegate.supportedCipherSuites
+        }
+
+        override fun createSocket(): Socket {
+            return configure(delegate.createSocket())
+        }
+
+        override fun createSocket(host: String, port: Int): Socket {
+            return configure(delegate.createSocket(host, port))
+        }
+
+        override fun createSocket(host: String, port: Int, localHost: InetAddress, localPort: Int): Socket {
+            return configure(delegate.createSocket(host, port, localHost, localPort))
+        }
+
+        override fun createSocket(host: InetAddress, port: Int): Socket {
+            return configure(delegate.createSocket(host, port))
+        }
+
+        override fun createSocket(
+            address: InetAddress,
+            port: Int,
+            localAddress: InetAddress,
+            localPort: Int
+        ): Socket {
+            return configure(delegate.createSocket(address, port, localAddress, localPort))
+        }
+
+        override fun createSocket(socket: Socket, host: String, port: Int, autoClose: Boolean): Socket {
+            return configure(delegate.createSocket(socket, host, port, autoClose))
+        }
+
+        private fun configure(socket: Socket): Socket {
+            try {
+                val sslSocket = socket as? SSLSocket
+                    ?: throw IllegalStateException("SSL socket factory returned a non-SSL socket")
+                sslSocket.enabledProtocols = filterEnabledProtocols(sslSocket.enabledProtocols)
+                return sslSocket
+            } catch (exception: Exception) {
+                try {
+                    socket.close()
+                } catch (_: Exception) {
+                }
+                throw exception
+            }
+        }
+    }
 }
\ No newline at end of file
diff --git a/app/src/test/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactoryTest.kt b/app/src/test/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactoryTest.kt
new file mode 100644
index 0000000..1919ab9
--- /dev/null
+++ b/app/src/test/kotlin/com/ivanovsky/passnotes/data/repository/file/webdav/HttpClientFactoryTest.kt
@@ -0,0 +1,50 @@
+package com.ivanovsky.passnotes.data.repository.file.webdav
+
+import org.junit.Assert.assertEquals
+import org.junit.Test
+
+class HttpClientFactoryTest {
+
+    @Test
+    fun `filterEnabledProtocols removes SSL and legacy TLS protocols while retaining TLSv1 2 and TLSv1 3`() {
+        val filteredProtocols = HttpClientFactory.filterEnabledProtocols(
+            arrayOf(
+                "SSL",
+                "SSLv2",
+                "SSLv2Hello",
+                "SSLv3",
+                "TLSv1",
+                "TLSv1.0",
+                "TLSv1.1",
+                "TLSv1.2",
+                "TLSv1.3"
+            )
+        )
+
+        assertEquals(listOf("TLSv1.2", "TLSv1.3"), filteredProtocols.toList())
+    }
+
+    @Test
+    fun `filterEnabledProtocols retains an unknown future TLS protocol`() {
+        val filteredProtocols = HttpClientFactory.filterEnabledProtocols(
+            arrayOf("TLSv1.4")
+        )
+
+        assertEquals(listOf("TLSv1.4"), filteredProtocols.toList())
+    }
+
+    @Test(expected = IllegalStateException::class)
+    fun `filterEnabledProtocols fails closed when only legacy protocols are enabled`() {
+        HttpClientFactory.filterEnabledProtocols(
+            arrayOf(
+                "SSL",
+                "SSLv2",
+                "SSLv2Hello",
+                "SSLv3",
+                "TLSv1",
+                "TLSv1.0",
+                "TLSv1.1"
+            )
+        )
+    }
+}
````
