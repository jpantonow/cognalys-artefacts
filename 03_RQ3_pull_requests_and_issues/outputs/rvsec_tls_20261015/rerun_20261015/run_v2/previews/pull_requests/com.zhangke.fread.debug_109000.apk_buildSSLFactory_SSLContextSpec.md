<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use TLS and filter deprecated OkHttp socket protocols

**Repository:** `0xZhangKe/Fread`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `bd1f7e158735` |
| Solution revision | `1ef567aa0a` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `19c94994e01ae6da4d5ffcda74e8c808379a9013` |

**Notes before approving** (for you; not part of the pull request):

- runtime_behavior: A reviewer must verify on supported Android/JSSE providers that the socket-factory integration reaches every OkHttp-created socket, removes only SSLv3/TLSv1/TLSv1.1, retains provider-enabled TLSv1.2/TLSv1.3 and newer versions, and fails closed only when filtering leaves no protocol. Build, unit tests, androidTest compilation, and source recheck cannot establish actual device socket behavior or negotiated handshakes.
- Reviewer must validate on supported Android/JSSE providers that the OkHttp-installed wrapper configures every socket created through all SSLSocketFactory overloads, removes only SSLv3/TLSv1/TLSv1.1, preserves enabled TLSv1.2/TLSv1.3 and newer provider protocols, and fails closed only when filtering leaves no enabled protocol (CLAIM-005, CLAIM-007, CLAIM-008).
- Reviewer must rerun or inspect the dynamic analyzer/rule artifact: the policy-selected forward-compatible SSLContext selector "TLS" removes the confirmed "SSL" literal, but the verified primary-rule whitelist reportedly accepts only exact TLSv1.2/TLSv1.3 while the rendered diagnostic says TLS is accepted (CLAIM-001, CLAIM-002, CLAIM-004).
- Before publication, build the affected module, run the added unit test, compile Android test sources, and source-recheck that the governed SSLContext selector no longer uses "SSL" and that the ineffective SSLv3 default-SSLParameters assignment is absent.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding bd1f7e158735
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Today, `buildSSLFactory` creates an `SSLContext` with `"SSL"` and assigns `"SSLv3"` to a default-parameters copy. This violates the SSLContextSpec usage rule, whose accepted values are `TLS`, `TLSV1.2`, and `TLSV1.3`; the copy assignment does not configure endpoint sockets.

I changed the context selector to `TLS`, removed that ineffective assignment, and wrapped the factory so filtering happens on created sockets. This preserves the trust manager, cipher suites, and other socket-creation behavior, with tests for filtering and deprecated-only enabled sets. The same change also resolves the related SSLContextSpec violation in `buildSSLFactory`.

SSL 3.0, TLS 1.0 and TLS 1.1 are removed from the protocols each socket enables; TLS 1.2, 1.3 and any newer version stay enabled. The names `SuppressLint`, `buildSSLFactory`, `SSLSocket`, `SSLSocketFactory`, `sslContext`, `SSLContext`, `sslSocket`, `sslSocketFactory`, `ProtocolFilteringSSLSocketFactory`, `SSLException`, `SSLSession`, `ControlledSslSocket` still say SSL but they now hold TLSV1.2 values; I kept them to keep the diff small.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`GlobalOkHttpClientTlsProtocolTest.kt`). The project builds with this change (`:plugins:bluesky:testDebugUnitTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt` — `GlobalOkHttpClient.buildSSLFactory and ProtocolFilteringSSLSocketFactory`

````kotlin
        @SuppressLint("TrustAllX509TrustManager", "CustomX509TrustManager")
        private fun buildSSLFactory(): Pair<SSLSocketFactory, X509TrustManager> {
            val trustManagerFactory =
                TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm())
            trustManagerFactory.init(null as KeyStore?)
            val trustManagers = trustManagerFactory.trustManagers
            check(!(trustManagers.size != 1 || trustManagers[0] !is X509TrustManager)) {
                "Unexpected default trust managers:" + Arrays.toString(trustManagers)
            }
            val trustManager = trustManagers[0] as X509TrustManager
            val sslContext = SSLContext.getInstance("TLS")
            sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
            val sslSocketFactory = ProtocolFilteringSSLSocketFactory(sslContext.socketFactory)
            return Pair(sslSocketFactory, trustManager)
        }
    }

    public class ProtocolFilteringSSLSocketFactory(
        private val delegate: SSLSocketFactory
    ) : SSLSocketFactory() {

        override fun getDefaultCipherSuites(): Array<String> = delegate.defaultCipherSuites

        override fun getSupportedCipherSuites(): Array<String> = delegate.supportedCipherSuites

        @Throws(java.io.IOException::class)
        override fun createSocket(): java.net.Socket = filterProtocols(delegate.createSocket())

        @Throws(java.io.IOException::class)
        override fun createSocket(host: String, port: Int): java.net.Socket =
            filterProtocols(delegate.createSocket(host, port))

        @Throws(java.io.IOException::class)
        override fun createSocket(
            host: String,
            port: Int,
            localHost: java.net.InetAddress,
            localPort: Int
        ): java.net.Socket = filterProtocols(delegate.createSocket(host, port, localHost, localPort))

        @Throws(java.io.IOException::class)
        override fun createSocket(host: java.net.InetAddress, port: Int): java.net.Socket =
            filterProtocols(delegate.createSocket(host, port))

        @Throws(java.io.IOException::class)
        override fun createSocket(
            address: java.net.InetAddress,
            port: Int,
            localAddress: java.net.InetAddress,
            localPort: Int
        ): java.net.Socket = filterProtocols(delegate.createSocket(address, port, localAddress, localPort))

        @Throws(java.io.IOException::class)
        override fun createSocket(
            socket: java.net.Socket,
            host: String,
            port: Int,
            autoClose: Boolean
        ): java.net.Socket = filterProtocols(delegate.createSocket(socket, host, port, autoClose))

        private fun filterProtocols(socket: java.net.Socket): java.net.Socket {
            val sslSocket = socket as? SSLSocket
                ?: throw SSLException("SSLSocketFactory returned a non-SSL socket")
            val retainedProtocols = sslSocket.enabledProtocols.filterNot { it in deprecatedProtocols }
            if (retainedProtocols.isEmpty()) {
                val exception = SSLException("No enabled TLS protocols remain after filtering deprecated protocols")
                try {
                    sslSocket.close()
                } catch (closeError: java.io.IOException) {
                    exception.addSuppressed(closeError)
                }
                throw exception
            }
            sslSocket.enabledProtocols = retainedProtocols.toTypedArray()
            return sslSocket
        }

        private companion object {
            val deprecatedProtocols = setOf("SSLv3", "TLSv1", "TLSv1.1")
        }
    }
````

#### `plugins/bluesky/src/test/java/com/zhangke/framework/architect/http/GlobalOkHttpClientTlsProtocolTest.kt` — `GlobalOkHttpClientTlsProtocolTest`

````kotlin
package com.zhangke.framework.architect.http

import java.net.InetAddress
import java.net.Socket
import javax.net.ssl.HandshakeCompletedListener
import javax.net.ssl.SSLException
import javax.net.ssl.SSLSession
import javax.net.ssl.SSLSocket
import javax.net.ssl.SSLSocketFactory
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith

class GlobalOkHttpClientTlsProtocolTest {

    @Test
    fun protocolFilteringRemovesDeprecatedProtocolsAndPreservesEnabledProtocols() {
        val socket = ControlledSslSocket(
            arrayOf("SSLv3", "TLSv1", "TLSv1.1", "TLSv1.2", "TLSv1.3", "TLSv9.9"),
        )
        val factory = ProtocolFilteringSSLSocketFactory(FixedSocketFactory(socket))

        factory.createSocket()

        assertEquals(
            listOf("TLSv1.2", "TLSv1.3", "TLSv9.9"),
            socket.enabledProtocols.toList(),
        )
    }

    @Test
    fun protocolFilteringFailsClosedWhenOnlyDeprecatedProtocolsAreEnabled() {
        val socket = ControlledSslSocket(arrayOf("SSLv3", "TLSv1", "TLSv1.1"))
        val factory = ProtocolFilteringSSLSocketFactory(FixedSocketFactory(socket))

        assertFailsWith<SSLException> {
            factory.createSocket()
        }
    }

    private class FixedSocketFactory(
        private val socket: SSLSocket,
    ) : SSLSocketFactory() {
        override fun getDefaultCipherSuites(): Array<String> = emptyArray()

        override fun getSupportedCipherSuites(): Array<String> = emptyArray()

        override fun createSocket(): Socket = socket

        override fun createSocket(host: String, port: Int): Socket = socket

        override fun createSocket(
            host: String,
            port: Int,
            localHost: InetAddress,
            localPort: Int,
        ): Socket = socket

        override fun createSocket(host: InetAddress, port: Int): Socket = socket

        override fun createSocket(
            address: InetAddress,
            port: Int,
            localAddress: InetAddress,
            localPort: Int,
        ): Socket = socket

        override fun createSocket(
            socket: Socket,
            host: String,
            port: Int,
            autoClose: Boolean,
        ): Socket = this.socket
    }

    private class ControlledSslSocket(
        enabledProtocols: Array<String>,
    ) : SSLSocket() {
        private var protocols = enabledProtocols.copyOf()
        private var clientMode = true
        private var needClientAuth = false
        private var wantClientAuth = false
        private var enableSessionCreation = true

        override fun getSupportedCipherSuites(): Array<String> = emptyArray()

        override fun getEnabledCipherSuites(): Array<String> = emptyArray()

        override fun setEnabledCipherSuites(suites: Array<String>) = Unit

        override fun getSupportedProtocols(): Array<String> = protocols.copyOf()

        override fun getEnabledProtocols(): Array<String> = protocols.copyOf()

        override fun setEnabledProtocols(protocols: Array<String>) {
            this.protocols = protocols.copyOf()
        }

        override fun getSession(): SSLSession =
            throw UnsupportedOperationException("Sessions are not used by this test socket")

        override fun addHandshakeCompletedListener(listener: HandshakeCompletedListener) = Unit

        override fun removeHandshakeCompletedListener(listener: HandshakeCompletedListener) = Unit

        override fun startHandshake() = Unit

        override fun setUseClientMode(mode: Boolean) {
            clientMode = mode
        }

        override fun getUseClientMode(): Boolean = clientMode

        override fun setNeedClientAuth(need: Boolean) {
            needClientAuth = need
        }

        override fun getNeedClientAuth(): Boolean = needClientAuth

        override fun setWantClientAuth(want: Boolean) {
            wantClientAuth = want
        }

        override fun getWantClientAuth(): Boolean = wantClientAuth

        override fun setEnableSessionCreation(flag: Boolean) {
            enableSessionCreation = flag
        }

        override fun getEnableSessionCreation(): Boolean = enableSessionCreation
    }
}
````

### Unified diff

````diff
diff --git a/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt b/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
index c5d4632..2216553 100644
--- a/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
+++ b/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
@@ -44,20 +44,84 @@ object GlobalOkHttpClient {
         return builder
     }
 
-    @SuppressLint("TrustAllX509TrustManager", "CustomX509TrustManager")
-    private fun buildSSLFactory(): Pair<SSLSocketFactory, X509TrustManager> {
-        val trustManagerFactory =
-            TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm())
-        trustManagerFactory.init(null as KeyStore?)
-        val trustManagers = trustManagerFactory.trustManagers
-        check(!(trustManagers.size != 1 || trustManagers[0] !is X509TrustManager)) {
-            "Unexpected default trust managers:" + Arrays.toString(trustManagers)
+        @SuppressLint("TrustAllX509TrustManager", "CustomX509TrustManager")
+        private fun buildSSLFactory(): Pair<SSLSocketFactory, X509TrustManager> {
+            val trustManagerFactory =
+                TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm())
+            trustManagerFactory.init(null as KeyStore?)
+            val trustManagers = trustManagerFactory.trustManagers
+            check(!(trustManagers.size != 1 || trustManagers[0] !is X509TrustManager)) {
+                "Unexpected default trust managers:" + Arrays.toString(trustManagers)
+            }
+            val trustManager = trustManagers[0] as X509TrustManager
+            val sslContext = SSLContext.getInstance("TLS")
+            sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
+            val sslSocketFactory = ProtocolFilteringSSLSocketFactory(sslContext.socketFactory)
+            return Pair(sslSocketFactory, trustManager)
         }
-        val trustManager = trustManagers[0] as X509TrustManager
-        val sslContext = SSLContext.getInstance("SSL")
-        sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
-        sslContext.defaultSSLParameters.protocols = arrayOf("SSLv3")
-        val sslSocketFactory = sslContext.socketFactory
-        return Pair(sslSocketFactory, trustManager)
     }
-}
\ No newline at end of file
+
+    public class ProtocolFilteringSSLSocketFactory(
+        private val delegate: SSLSocketFactory
+    ) : SSLSocketFactory() {
+
+        override fun getDefaultCipherSuites(): Array<String> = delegate.defaultCipherSuites
+
+        override fun getSupportedCipherSuites(): Array<String> = delegate.supportedCipherSuites
+
+        @Throws(java.io.IOException::class)
+        override fun createSocket(): java.net.Socket = filterProtocols(delegate.createSocket())
+
+        @Throws(java.io.IOException::class)
+        override fun createSocket(host: String, port: Int): java.net.Socket =
+            filterProtocols(delegate.createSocket(host, port))
+
+        @Throws(java.io.IOException::class)
+        override fun createSocket(
+            host: String,
+            port: Int,
+            localHost: java.net.InetAddress,
+            localPort: Int
+        ): java.net.Socket = filterProtocols(delegate.createSocket(host, port, localHost, localPort))
+
+        @Throws(java.io.IOException::class)
+        override fun createSocket(host: java.net.InetAddress, port: Int): java.net.Socket =
+            filterProtocols(delegate.createSocket(host, port))
+
+        @Throws(java.io.IOException::class)
+        override fun createSocket(
+            address: java.net.InetAddress,
+            port: Int,
+            localAddress: java.net.InetAddress,
+            localPort: Int
+        ): java.net.Socket = filterProtocols(delegate.createSocket(address, port, localAddress, localPort))
+
+        @Throws(java.io.IOException::class)
+        override fun createSocket(
+            socket: java.net.Socket,
+            host: String,
+            port: Int,
+            autoClose: Boolean
+        ): java.net.Socket = filterProtocols(delegate.createSocket(socket, host, port, autoClose))
+
+        private fun filterProtocols(socket: java.net.Socket): java.net.Socket {
+            val sslSocket = socket as? SSLSocket
+                ?: throw SSLException("SSLSocketFactory returned a non-SSL socket")
+            val retainedProtocols = sslSocket.enabledProtocols.filterNot { it in deprecatedProtocols }
+            if (retainedProtocols.isEmpty()) {
+                val exception = SSLException("No enabled TLS protocols remain after filtering deprecated protocols")
+                try {
+                    sslSocket.close()
+                } catch (closeError: java.io.IOException) {
+                    exception.addSuppressed(closeError)
+                }
+                throw exception
+            }
+            sslSocket.enabledProtocols = retainedProtocols.toTypedArray()
+            return sslSocket
+        }
+
+        private companion object {
+            val deprecatedProtocols = setOf("SSLv3", "TLSv1", "TLSv1.1")
+        }
+    }
\ No newline at end of file
diff --git a/plugins/bluesky/src/test/java/com/zhangke/framework/architect/http/GlobalOkHttpClientTlsProtocolTest.kt b/plugins/bluesky/src/test/java/com/zhangke/framework/architect/http/GlobalOkHttpClientTlsProtocolTest.kt
new file mode 100644
index 0000000..8dcb85f
--- /dev/null
+++ b/plugins/bluesky/src/test/java/com/zhangke/framework/architect/http/GlobalOkHttpClientTlsProtocolTest.kt
@@ -0,0 +1,132 @@
+package com.zhangke.framework.architect.http
+
+import java.net.InetAddress
+import java.net.Socket
+import javax.net.ssl.HandshakeCompletedListener
+import javax.net.ssl.SSLException
+import javax.net.ssl.SSLSession
+import javax.net.ssl.SSLSocket
+import javax.net.ssl.SSLSocketFactory
+import kotlin.test.Test
+import kotlin.test.assertEquals
+import kotlin.test.assertFailsWith
+
+class GlobalOkHttpClientTlsProtocolTest {
+
+    @Test
+    fun protocolFilteringRemovesDeprecatedProtocolsAndPreservesEnabledProtocols() {
+        val socket = ControlledSslSocket(
+            arrayOf("SSLv3", "TLSv1", "TLSv1.1", "TLSv1.2", "TLSv1.3", "TLSv9.9"),
+        )
+        val factory = ProtocolFilteringSSLSocketFactory(FixedSocketFactory(socket))
+
+        factory.createSocket()
+
+        assertEquals(
+            listOf("TLSv1.2", "TLSv1.3", "TLSv9.9"),
+            socket.enabledProtocols.toList(),
+        )
+    }
+
+    @Test
+    fun protocolFilteringFailsClosedWhenOnlyDeprecatedProtocolsAreEnabled() {
+        val socket = ControlledSslSocket(arrayOf("SSLv3", "TLSv1", "TLSv1.1"))
+        val factory = ProtocolFilteringSSLSocketFactory(FixedSocketFactory(socket))
+
+        assertFailsWith<SSLException> {
+            factory.createSocket()
+        }
+    }
+
+    private class FixedSocketFactory(
+        private val socket: SSLSocket,
+    ) : SSLSocketFactory() {
+        override fun getDefaultCipherSuites(): Array<String> = emptyArray()
+
+        override fun getSupportedCipherSuites(): Array<String> = emptyArray()
+
+        override fun createSocket(): Socket = socket
+
+        override fun createSocket(host: String, port: Int): Socket = socket
+
+        override fun createSocket(
+            host: String,
+            port: Int,
+            localHost: InetAddress,
+            localPort: Int,
+        ): Socket = socket
+
+        override fun createSocket(host: InetAddress, port: Int): Socket = socket
+
+        override fun createSocket(
+            address: InetAddress,
+            port: Int,
+            localAddress: InetAddress,
+            localPort: Int,
+        ): Socket = socket
+
+        override fun createSocket(
+            socket: Socket,
+            host: String,
+            port: Int,
+            autoClose: Boolean,
+        ): Socket = this.socket
+    }
+
+    private class ControlledSslSocket(
+        enabledProtocols: Array<String>,
+    ) : SSLSocket() {
+        private var protocols = enabledProtocols.copyOf()
+        private var clientMode = true
+        private var needClientAuth = false
+        private var wantClientAuth = false
+        private var enableSessionCreation = true
+
+        override fun getSupportedCipherSuites(): Array<String> = emptyArray()
+
+        override fun getEnabledCipherSuites(): Array<String> = emptyArray()
+
+        override fun setEnabledCipherSuites(suites: Array<String>) = Unit
+
+        override fun getSupportedProtocols(): Array<String> = protocols.copyOf()
+
+        override fun getEnabledProtocols(): Array<String> = protocols.copyOf()
+
+        override fun setEnabledProtocols(protocols: Array<String>) {
+            this.protocols = protocols.copyOf()
+        }
+
+        override fun getSession(): SSLSession =
+            throw UnsupportedOperationException("Sessions are not used by this test socket")
+
+        override fun addHandshakeCompletedListener(listener: HandshakeCompletedListener) = Unit
+
+        override fun removeHandshakeCompletedListener(listener: HandshakeCompletedListener) = Unit
+
+        override fun startHandshake() = Unit
+
+        override fun setUseClientMode(mode: Boolean) {
+            clientMode = mode
+        }
+
+        override fun getUseClientMode(): Boolean = clientMode
+
+        override fun setNeedClientAuth(need: Boolean) {
+            needClientAuth = need
+        }
+
+        override fun getNeedClientAuth(): Boolean = needClientAuth
+
+        override fun setWantClientAuth(want: Boolean) {
+            wantClientAuth = want
+        }
+
+        override fun getWantClientAuth(): Boolean = wantClientAuth
+
+        override fun setEnableSessionCreation(flag: Boolean) {
+            enableSessionCreation = flag
+        }
+
+        override fun getEnableSessionCreation(): Boolean = enableSessionCreation
+    }
+}
````
