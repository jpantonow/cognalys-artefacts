<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Filter legacy TLS protocols without pinning TLS versions

**Repository:** `etesync/android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `d28032440293` |
| Solution revision | `7704eb55e9` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `d3c45d6dcf9fea69f3a6e98f46b83910e42cf8b5` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding d28032440293
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## What does this implement/fix?

| Property | Value |
|---|---|
| Method | `build` |
| Class | `com.etesync.syncadapter.HttpClient$Builder` |
| File | `app/src/main/java/com/etesync/syncadapter/HttpClient.kt` |
| Specification | `SSLContextSpec` |
| Analysis tool | `ape` |

## Summary

### Observed dynamic-analysis failure

The dynamic-analysis run by `ape` reported (`SSLContextSpec`) while exercising `com.etesync.syncadapter.HttpClient$Builder.build`:

> expecting one of {TLSv1.2, TLSv1.3} but found TLS.

### Root cause

A source-level literal whitelist mismatch is confirmed: HttpClient.Builder.build creates an SSLContext with the generic algorithm literal "TLS", rather than either listed literal "TLSv1.2" or "TLSv1.3". This confirms the bounded detector predicate mismatch, but does not establish that legacy TLS is enabled or negotiated at runtime.

### Correction strategy

Retain SSLContext("TLS") and begin with each provider-created socket's enabled-protocol set. Remove only explicit legacy SSL and TLSv1/TLSv1.0/TLSv1.1 names, retain recognized and unknown non-legacy future protocol names, never enable provider-disabled protocols, and fail closed if no acceptable protocol remains.

### Coordinated changes

- `app/src/main/java/com/etesync/syncadapter/HttpClient.kt`: Provides a top-level internal, non-reflective test seam and an internal delegating SSLSocketFactory. Each createSocket overload configures only the newly created socket, filtering its current provider-enabled protocol list in order. The helper removes all SSL-prefixed names and exactly TLSv1, TLSv1.0, and TLSv1.1, retains all other provider-enabled names, and throws SSLException before any enabledProtocols assignment when no acceptable protocol remains.; Retains the generic TLS SSLContext and its existing key-manager/trust-manager initialization, but installs the filtering wrapper as the socket factory. The same selected trustManager remains the second sslSocketFactory argument, and the existing hostnameVerifier wiring is unchanged.
- `app/src/androidTest/java/com/etesync/syncadapter/HttpClientProtocolFilterTest.kt`: Exercises the top-level internal filterEnabledTlsProtocols seam supplied by the coordinated HttpClient.kt edit. The first test verifies removal of SSL-prefixed names and TLSv1/TLSv1.0/TLSv1.1, preservation of TLSv1.2, TLSv1.3, and an unknown future TLSv1.4 name in provider order, and confirms that no absent provider protocol is introduced. The second test verifies that an all-legacy input fails with SSLException rather than yielding an empty or broadened enabled-protocol configuration.

### Verification included

- In app/src/androidTest/java/com/etesync/syncadapter/HttpClientProtocolFilterTest.kt, verify removal of representative SSL-prefixed names plus TLSv1, TLSv1.0, and TLSv1.1.
- In app/src/androidTest/java/com/etesync/syncadapter/HttpClientProtocolFilterTest.kt, verify TLSv1.2, TLSv1.3, and an unknown future non-legacy TLS name remain in original order and no absent provider protocol is introduced.
- In app/src/androidTest/java/com/etesync/syncadapter/HttpClientProtocolFilterTest.kt, verify an input containing only filtered legacy protocols fails closed with SSLException.
- Verify SSL-prefixed names and TLSv1/TLSv1.0/TLSv1.1 are removed from a representative provider-enabled list.
- Verify TLSv1.2, TLSv1.3, and an unknown future TLS protocol remain in original order and that no provider-disabled protocol is introduced.
- Verify an all-legacy provider-enabled list throws SSLException to fail closed.

### Residual review requirements

The patch remains review-only until these assumptions are confirmed:

- The Android instrumentation test compilation is configured as a Kotlin friend of the main module, permitting access to this file's internal top-level filtering seam.
- The project's Android/Kotlin toolchain accepts nullable parameter overrides for the unannotated Java SSLSocketFactory overloads; this is the standard platform-type override form but should be compiled on the supported toolchain.
- Supported TLS endpoints negotiate at least one protocol that remains provider-enabled after the per-socket legacy filtering; endpoint/runtime validation remains required.
- The analyzer may continue to report the retained SSLContext.getInstance("TLS") literal even though effective socket configuration rejects legacy protocols.
- The coordinated production edit exposes filterEnabledTlsProtocols as the specified top-level internal function in the same package, allowing this Android test source to access it through Kotlin module friend-path configuration.
- JUnit 4 APIs are available to the androidTest source set, as is customary for Android instrumentation tests.
- The production filter treats every SSL-prefixed name as legacy and preserves non-legacy future TLS names such as TLSv1.4 exactly as required by the supplied contract.

## How was this tested?

- [x] Automated test coverage added in 2 test file(s)
- [x] Project compiles successfully (`:app:assembleDebugAndroidTest`)
- [ ] Confirmed by a project maintainer

## Reviewer notes

Do not merge until these assumptions and blockers are resolved:

- The Android instrumentation test compilation is configured as a Kotlin friend of the main module, permitting access to this file's internal top-level filtering seam.
- The project's Android/Kotlin toolchain accepts nullable parameter overrides for the unannotated Java SSLSocketFactory overloads; this is the standard platform-type override form but should be compiled on the supported toolchain.
- Supported TLS endpoints negotiate at least one protocol that remains provider-enabled after the per-socket legacy filtering; endpoint/runtime validation remains required.
- The analyzer may continue to report the retained SSLContext.getInstance("TLS") literal even though effective socket configuration rejects legacy protocols.
- The coordinated production edit exposes filterEnabledTlsProtocols as the specified top-level internal function in the same package, allowing this Android test source to access it through Kotlin module friend-path configuration.
- JUnit 4 APIs are available to the androidTest source set, as is customary for Android instrumentation tests.
- The production filter treats every SSL-prefixed name as legacy and preserves non-legacy future TLS names such as TLSv1.4 exactly as required by the supplied contract.

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving software security analysis.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/etesync/syncadapter/HttpClient.kt` — `filterEnabledTlsProtocols and TlsProtocolFilteringSocketFactory`

````kotlin
internal fun filterEnabledTlsProtocols(enabledProtocols: Array<String>): Array<String> {
    val filteredProtocols = enabledProtocols.filterNot { protocol ->
        protocol.startsWith("SSL") ||
                protocol == "TLSv1" ||
                protocol == "TLSv1.0" ||
                protocol == "TLSv1.1"
    }

    if (filteredProtocols.isEmpty())
        throw SSLException("No supported TLS protocols remain after filtering legacy protocols")

    return filteredProtocols.toTypedArray()
}

internal class TlsProtocolFilteringSocketFactory internal constructor(
        private val delegate: SSLSocketFactory
) : SSLSocketFactory() {

    override fun getDefaultCipherSuites(): Array<String> = delegate.defaultCipherSuites

    override fun getSupportedCipherSuites(): Array<String> = delegate.supportedCipherSuites

    override fun createSocket(): Socket = configure(delegate.createSocket())

    override fun createSocket(host: String?, port: Int): Socket =
            configure(delegate.createSocket(host, port))

    override fun createSocket(host: String?, port: Int, localHost: java.net.InetAddress?, localPort: Int): Socket =
            configure(delegate.createSocket(host, port, localHost, localPort))

    override fun createSocket(host: java.net.InetAddress?, port: Int): Socket =
            configure(delegate.createSocket(host, port))

    override fun createSocket(host: java.net.InetAddress?, port: Int, localHost: java.net.InetAddress?, localPort: Int): Socket =
            configure(delegate.createSocket(host, port, localHost, localPort))

    override fun createSocket(socket: Socket?, host: String?, port: Int, autoClose: Boolean): Socket =
            configure(delegate.createSocket(socket, host, port, autoClose))

    private fun configure(socket: Socket): Socket {
        val sslSocket = socket as? SSLSocket
                ?: throw SSLException("TLS socket factory created a non-SSL socket")
        sslSocket.enabledProtocols = filterEnabledTlsProtocols(sslSocket.enabledProtocols)
        return sslSocket
    }
}

class HttpClient private constructor(
        val okHttpClient: OkHttpClient,
        private val certManager: CustomCertManager?
): AutoCloseable {
````

#### `app/src/main/java/com/etesync/syncadapter/HttpClient.kt` — `HttpClient.Builder.build`

````kotlin
        fun build(): HttpClient {
            val trustManager = certManager ?: {
                val factory = TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm())
                factory.init(null as KeyStore?)
                factory.trustManagers.first() as X509TrustManager
            }()

            val hostnameVerifier = certManager?.hostnameVerifier(OkHostnameVerifier)
                    ?: OkHostnameVerifier

            var keyManager: KeyManager? = null
            certificateAlias?.let { alias ->
                try {
                    val context = requireNotNull(context)

                    // get provider certificate and private key
                    val certs = KeyChain.getCertificateChain(context, alias) ?: return@let
                    val key = KeyChain.getPrivateKey(context, alias) ?: return@let
                    logger.fine("Using provider certificate $alias for authentication (chain length: ${certs.size})")

                    // create Android KeyStore (performs key operations without revealing secret data to DAVx5)
                    val keyStore = KeyStore.getInstance("AndroidKeyStore")
                    keyStore.load(null)

                    // create KeyManager
                    keyManager = object: X509ExtendedKeyManager() {
                        override fun getServerAliases(p0: String?, p1: Array<out Principal>?): Array<String>? = null
                        override fun chooseServerAlias(p0: String?, p1: Array<out Principal>?, p2: Socket?) = null

                        override fun getClientAliases(p0: String?, p1: Array<out Principal>?) =
                                arrayOf(alias)

                        override fun chooseClientAlias(p0: Array<out String>?, p1: Array<out Principal>?, p2: Socket?) =
                                alias

                        override fun getCertificateChain(forAlias: String?) =
                                certs.takeIf { forAlias == alias }

                        override fun getPrivateKey(forAlias: String?) =
                                key.takeIf { forAlias == alias }
                    }

                    // HTTP/2 doesn't support client certificates (yet)
                    // see https://tools.ietf.org/html/draft-ietf-httpbis-http2-secondary-certs-04
                    orig.protocols(listOf(Protocol.HTTP_1_1))
                } catch (e: Exception) {
                    logger.log(Level.SEVERE, "Couldn't set up provider certificate authentication", e)
                }
            }

            val sslContext = SSLContext.getInstance("TLS")
            sslContext.init(
                    if (keyManager != null) arrayOf(keyManager) else null,
                    arrayOf(trustManager),
                    null)
            orig.sslSocketFactory(TlsProtocolFilteringSocketFactory(sslContext.socketFactory), trustManager)
            orig.hostnameVerifier(hostnameVerifier)

            return HttpClient(orig.build(), certManager)
        }
````

#### `app/src/androidTest/java/com/etesync/syncadapter/HttpClientProtocolFilterTest.kt` — `HttpClientProtocolFilterTest`

````kotlin
package com.etesync.syncadapter

import java.util.Arrays
import javax.net.ssl.SSLException
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Assert.fail
import org.junit.Test

class HttpClientProtocolFilterTest {
    @Test
    fun filterEnabledTlsProtocols_removesLegacyProtocolsWithoutAddingOrReorderingProtocols() {
        val providerEnabledProtocols = arrayOf(
            "SSL",
            "SSLv2Hello",
            "SSLv3",
            "TLSv1",
            "TLSv1.0",
            "TLSv1.1",
            "TLSv1.2",
            "TLSv1.3",
            "TLSv1.4"
        )

        val filteredProtocols = filterEnabledTlsProtocols(providerEnabledProtocols)

        assertEquals(
            Arrays.asList("TLSv1.2", "TLSv1.3", "TLSv1.4"),
            filteredProtocols.toList()
        )
        assertTrue(filteredProtocols.size < providerEnabledProtocols.size)
        for (protocol in filteredProtocols) {
            assertTrue(
                "Filtered protocol $protocol was not enabled by the provider",
                providerEnabledProtocols.contains(protocol)
            )
        }
        assertFalse(filteredProtocols.contains("TLSv1.5"))
    }

    @Test
    fun filterEnabledTlsProtocols_failsClosedWhenOnlyLegacyProtocolsAreEnabled() {
        try {
            filterEnabledTlsProtocols(
                arrayOf("SSL", "SSLv2Hello", "SSLv3", "TLSv1", "TLSv1.0", "TLSv1.1")
            )
            fail("Filtering an all-legacy provider protocol list must fail closed")
        } catch (_: SSLException) {
            // Expected: assigning an empty or broadened protocol list is forbidden.
        }
    }
}
````

#### `app/src/androidTest/java/com/etesync/syncadapter/ui/setup/DavResourceFinderTest.java` — `DavResourceFinderTest.initServerAndClient`

````java
        client = new HttpClient.Builder(null, null, java.util.logging.Logger.getLogger(HttpClient.class.getName())).build().getOkHttpClient();
````

#### `app/src/androidTest/java/com/etesync/syncadapter/ui/setup/DavResourceFinderTest.java` — `DavResourceFinderTest.TestDispatcher.dispatch`

````java
                java.util.logging.Logger.getLogger(DavResourceFinderTest.class.getName()).info("Sending props: " + props);
````

### Unified diff

````diff
diff --git a/app/src/androidTest/java/com/etesync/syncadapter/HttpClientProtocolFilterTest.kt b/app/src/androidTest/java/com/etesync/syncadapter/HttpClientProtocolFilterTest.kt
new file mode 100644
index 0000000..aa50c35
--- /dev/null
+++ b/app/src/androidTest/java/com/etesync/syncadapter/HttpClientProtocolFilterTest.kt
@@ -0,0 +1,53 @@
+package com.etesync.syncadapter
+
+import java.util.Arrays
+import javax.net.ssl.SSLException
+import org.junit.Assert.assertEquals
+import org.junit.Assert.assertFalse
+import org.junit.Assert.assertTrue
+import org.junit.Assert.fail
+import org.junit.Test
+
+class HttpClientProtocolFilterTest {
+    @Test
+    fun filterEnabledTlsProtocols_removesLegacyProtocolsWithoutAddingOrReorderingProtocols() {
+        val providerEnabledProtocols = arrayOf(
+            "SSL",
+            "SSLv2Hello",
+            "SSLv3",
+            "TLSv1",
+            "TLSv1.0",
+            "TLSv1.1",
+            "TLSv1.2",
+            "TLSv1.3",
+            "TLSv1.4"
+        )
+
+        val filteredProtocols = filterEnabledTlsProtocols(providerEnabledProtocols)
+
+        assertEquals(
+            Arrays.asList("TLSv1.2", "TLSv1.3", "TLSv1.4"),
+            filteredProtocols.toList()
+        )
+        assertTrue(filteredProtocols.size < providerEnabledProtocols.size)
+        for (protocol in filteredProtocols) {
+            assertTrue(
+                "Filtered protocol $protocol was not enabled by the provider",
+                providerEnabledProtocols.contains(protocol)
+            )
+        }
+        assertFalse(filteredProtocols.contains("TLSv1.5"))
+    }
+
+    @Test
+    fun filterEnabledTlsProtocols_failsClosedWhenOnlyLegacyProtocolsAreEnabled() {
+        try {
+            filterEnabledTlsProtocols(
+                arrayOf("SSL", "SSLv2Hello", "SSLv3", "TLSv1", "TLSv1.0", "TLSv1.1")
+            )
+            fail("Filtering an all-legacy provider protocol list must fail closed")
+        } catch (_: SSLException) {
+            // Expected: assigning an empty or broadened protocol list is forbidden.
+        }
+    }
+}
diff --git a/app/src/main/java/com/etesync/syncadapter/HttpClient.kt b/app/src/main/java/com/etesync/syncadapter/HttpClient.kt
index c3574f6..b32e8f0 100644
--- a/app/src/main/java/com/etesync/syncadapter/HttpClient.kt
+++ b/app/src/main/java/com/etesync/syncadapter/HttpClient.kt
@@ -30,6 +30,53 @@ import java.util.concurrent.TimeUnit
 import java.util.logging.Level
 import javax.net.ssl.*
 
+internal fun filterEnabledTlsProtocols(enabledProtocols: Array<String>): Array<String> {
+    val filteredProtocols = enabledProtocols.filterNot { protocol ->
+        protocol.startsWith("SSL") ||
+                protocol == "TLSv1" ||
+                protocol == "TLSv1.0" ||
+                protocol == "TLSv1.1"
+    }
+
+    if (filteredProtocols.isEmpty())
+        throw SSLException("No supported TLS protocols remain after filtering legacy protocols")
+
+    return filteredProtocols.toTypedArray()
+}
+
+internal class TlsProtocolFilteringSocketFactory internal constructor(
+        private val delegate: SSLSocketFactory
+) : SSLSocketFactory() {
+
+    override fun getDefaultCipherSuites(): Array<String> = delegate.defaultCipherSuites
+
+    override fun getSupportedCipherSuites(): Array<String> = delegate.supportedCipherSuites
+
+    override fun createSocket(): Socket = configure(delegate.createSocket())
+
+    override fun createSocket(host: String?, port: Int): Socket =
+            configure(delegate.createSocket(host, port))
+
+    override fun createSocket(host: String?, port: Int, localHost: java.net.InetAddress?, localPort: Int): Socket =
+            configure(delegate.createSocket(host, port, localHost, localPort))
+
+    override fun createSocket(host: java.net.InetAddress?, port: Int): Socket =
+            configure(delegate.createSocket(host, port))
+
+    override fun createSocket(host: java.net.InetAddress?, port: Int, localHost: java.net.InetAddress?, localPort: Int): Socket =
+            configure(delegate.createSocket(host, port, localHost, localPort))
+
+    override fun createSocket(socket: Socket?, host: String?, port: Int, autoClose: Boolean): Socket =
+            configure(delegate.createSocket(socket, host, port, autoClose))
+
+    private fun configure(socket: Socket): Socket {
+        val sslSocket = socket as? SSLSocket
+                ?: throw SSLException("TLS socket factory created a non-SSL socket")
+        sslSocket.enabledProtocols = filterEnabledTlsProtocols(sslSocket.enabledProtocols)
+        return sslSocket
+    }
+}
+
 class HttpClient private constructor(
         val okHttpClient: OkHttpClient,
         private val certManager: CustomCertManager?
@@ -234,7 +281,7 @@ class HttpClient private constructor(
                     if (keyManager != null) arrayOf(keyManager) else null,
                     arrayOf(trustManager),
                     null)
-            orig.sslSocketFactory(sslContext.socketFactory, trustManager)
+            orig.sslSocketFactory(TlsProtocolFilteringSocketFactory(sslContext.socketFactory), trustManager)
             orig.hostnameVerifier(hostnameVerifier)
 
             return HttpClient(orig.build(), certManager)
````
