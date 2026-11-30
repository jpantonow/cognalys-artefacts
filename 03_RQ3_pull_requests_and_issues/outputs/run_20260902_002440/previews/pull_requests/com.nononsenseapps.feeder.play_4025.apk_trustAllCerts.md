<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Fix trustAllCerts

**Repository:** `spacecowboy/Feeder`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `f35c9589f426` |
| Solution revision | `ccb2841069` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `67d83caaf16c2c674905cfbf356d9971a84d3c44` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding f35c9589f426
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## What does this implement/fix?

| Property | Value |
|---|---|
| Method | `trustAllCerts` |
| Class | `com.nononsenseapps.jsonfeed.OkHttpBuilderExtensionsKt` |
| File | `app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt` |
| Specification | `SSLContextSpec` |
| Analysis tool | `droidbot:dfs_naive` |

## Summary

### Observed dynamic-analysis failure

The dynamic-analysis run by `droidbot:dfs_naive` reported (`SSLContextSpec`) while exercising `com.nononsenseapps.jsonfeed.OkHttpBuilderExtensionsKt.trustAllCerts`:

> expecting one of {TLSv1.2, TLSv1.3} but found TLS.

### Root cause

The application passes the generic literal "TLS" to SSLContext.getInstance, while the reported SSLContextSpec predicate accepts only TLSv1.2 or TLSv1.3. The literal mismatch is confirmed; the effective negotiated protocol remains unproven.

### Correction strategy

Preserve the provider-selected generic TLS context so later protocol versions remain negotiable. Enforce the security property at the connection/socket layer by removing only explicit legacy protocol names (SSL variants, TLSv1, and TLSv1.0/TLSv1.1) from the provider-enabled protocols. Start from the provider's enabled protocols rather than constructing a closed TLSv1.2/TLSv1.3 allowlist, retain unknown future TLS versions, and fail closed if filtering leaves no protocol.

### Coordinated changes

- `app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt`: Preserves the existing public Builder extension and provider-selected generic TLS context, but applies an internal SSLSocketFactory wrapper at the effective connection boundary. The internal filter is a non-reflective test seam that removes SSL variants and TLSv1/TLSv1.0/TLSv1.1, retains all other provider-enabled names, and throws IOException rather than allowing a socket with no acceptable protocol. The existing trust-manager and hostname-verifier behavior is otherwise unchanged.
- `app/src/androidTest/java/com/nononsenseapps/feeder/DateFormattingTest.kt`: Imports the internal, package-visible TLS filtering test seam and the assertion types needed to verify successful filtering and IOException fail-closed behavior without reflection.; Directly verifies that SSL-prefixed and TLSv1/TLSv1.0/TLSv1.1 protocols are removed, provider-enabled TLSv1.2 and TLSv1.3 remain, an unknown future TLS name remains, and an all-legacy protocol set throws IOException rather than creating an insecure empty configuration.

### Verification included

- Legacy SSL, TLSv1, TLSv1.0, and TLSv1.1 names are removed.
- TLSv1.2 and TLSv1.3 remain when originally enabled.
- An unknown future TLS protocol name remains enabled.
- Filtering fails closed with IOException when no acceptable protocol remains.

### Residual review requirements

The patch remains review-only until these assumptions are confirmed:

- Android test sources compile as a friend of the app module and can access the internal filterLegacyTlsProtocols test seam.
- All relevant OkHttp TLS connections obtain SSL sockets through one of the SSLSocketFactory createSocket overloads overridden here.
- The supplied source does not establish whether every Android provider accepts assignment of its existing enabled-protocol array; runtime validation is required on supported providers.
- Analyzer acceptance for the retained SSLContext.getInstance("TLS") literal remains unresolved; this change enforces the effective protocol policy rather than claiming to silence a literal-only finding.
- The coordinated production edit declares filterLegacyTlsProtocols as an internal top-level function accepting Array<String>, returning Array<String>, and throwing IOException when filtering produces no enabled protocols.
- Android instrumentation tests compile as a friend source set with access to the production module's Kotlin internal declarations.
- The pre-existing date-formatting APIs referenced elsewhere in this supplied test file remain available; this targeted TLS test change does not migrate unrelated existing coverage.
- Runtime socket-provider behavior and analyzer acceptance remain subject to review-only validation.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] Project compiles successfully (`:app:assembleFdroidDebugAndroidTest`)
- [ ] Confirmed by a project maintainer

## Reviewer notes

Do not merge until these assumptions and blockers are resolved:

- Android test sources compile as a friend of the app module and can access the internal filterLegacyTlsProtocols test seam.
- All relevant OkHttp TLS connections obtain SSL sockets through one of the SSLSocketFactory createSocket overloads overridden here.
- The supplied source does not establish whether every Android provider accepts assignment of its existing enabled-protocol array; runtime validation is required on supported providers.
- Analyzer acceptance for the retained SSLContext.getInstance("TLS") literal remains unresolved; this change enforces the effective protocol policy rather than claiming to silence a literal-only finding.
- The coordinated production edit declares filterLegacyTlsProtocols as an internal top-level function accepting Array<String>, returning Array<String>, and throwing IOException when filtering produces no enabled protocols.
- Android instrumentation tests compile as a friend source set with access to the production module's Kotlin internal declarations.
- The pre-existing date-formatting APIs referenced elsewhere in this supplied test file remain available; this targeted TLS test change does not migrate unrelated existing coverage.
- Runtime socket-provider behavior and analyzer acceptance remain subject to review-only validation.

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving software security analysis.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt` — `trustAllCerts`

````kotlin
package com.nononsenseapps.jsonfeed

import okhttp3.OkHttpClient
import java.io.IOException
import java.net.InetAddress
import java.net.Socket
import java.security.KeyManagementException
import java.security.NoSuchAlgorithmException
import java.security.cert.X509Certificate
import javax.net.ssl.HostnameVerifier
import javax.net.ssl.SSLContext
import javax.net.ssl.SSLSocket
import javax.net.ssl.SSLSocketFactory
import javax.net.ssl.TrustManager
import javax.net.ssl.X509TrustManager

fun OkHttpClient.Builder.trustAllCerts() {
    try {
        val trustManager =
            object : X509TrustManager {
                override fun checkClientTrusted(
                    chain: Array<out X509Certificate>?,
                    authType: String?,
                ) {
                }

                override fun checkServerTrusted(
                    chain: Array<out X509Certificate>?,
                    authType: String?,
                ) {
                }

                override fun getAcceptedIssuers(): Array<X509Certificate> = emptyArray()
            }

        val sslContext = SSLContext.getInstance("TLS")
        sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
        val sslSocketFactory = ProtocolFilteringSslSocketFactory(sslContext.socketFactory)

        sslSocketFactory(sslSocketFactory, trustManager)
            .hostnameVerifier(HostnameVerifier { _, _ -> true })
    } catch (e: NoSuchAlgorithmException) {
        // ignore
    } catch (e: KeyManagementException) {
        // ignore
    }
}

internal fun filterLegacyTlsProtocols(enabledProtocols: Array<String>): Array<String> {
    val filteredProtocols = enabledProtocols.filterNot(::isLegacyTlsProtocol).toTypedArray()
    if (filteredProtocols.isEmpty()) {
        throw IOException("No acceptable TLS protocols remain enabled")
    }
    return filteredProtocols
}

private fun isLegacyTlsProtocol(protocol: String): Boolean =
    protocol.startsWith(prefix = "SSL", ignoreCase = true) ||
        protocol.equals("TLSv1", ignoreCase = true) ||
        protocol.equals("TLSv1.0", ignoreCase = true) ||
        protocol.equals("TLSv1.1", ignoreCase = true)

private class ProtocolFilteringSslSocketFactory(
    private val delegate: SSLSocketFactory,
) : SSLSocketFactory() {
    override fun getDefaultCipherSuites(): Array<String> = delegate.defaultCipherSuites

    override fun getSupportedCipherSuites(): Array<String> = delegate.supportedCipherSuites

    @Throws(IOException::class)
    override fun createSocket(): Socket = configure(delegate.createSocket())

    @Throws(IOException::class)
    override fun createSocket(host: String, port: Int): Socket =
        configure(delegate.createSocket(host, port))

    @Throws(IOException::class)
    override fun createSocket(
        host: String,
        port: Int,
        localHost: InetAddress,
        localPort: Int,
    ): Socket = configure(delegate.createSocket(host, port, localHost, localPort))

    @Throws(IOException::class)
    override fun createSocket(host: InetAddress, port: Int): Socket =
        configure(delegate.createSocket(host, port))

    @Throws(IOException::class)
    override fun createSocket(
        address: InetAddress,
        port: Int,
        localAddress: InetAddress,
        localPort: Int,
    ): Socket = configure(delegate.createSocket(address, port, localAddress, localPort))

    @Throws(IOException::class)
    override fun createSocket(socket: Socket, host: String, port: Int, autoClose: Boolean): Socket =
        configure(delegate.createSocket(socket, host, port, autoClose))

    private fun configure(socket: Socket): Socket {
        if (socket is SSLSocket) {
            try {
                socket.enabledProtocols = filterLegacyTlsProtocols(socket.enabledProtocols)
            } catch (e: IOException) {
                try {
                    socket.close()
                } catch (_: IOException) {
                    // Preserve the protocol-filtering failure.
                }
                throw e
            }
        }
        return socket
    }
}
````

#### `app/src/androidTest/java/com/nononsenseapps/feeder/DateFormattingTest.kt` — `imports`

````kotlin
import android.content.Context
import android.content.res.Configuration
import android.os.ParcelFileDescriptor
import android.provider.Settings
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.nononsenseapps.feeder.archmodel.formatForFeed
import com.nononsenseapps.feeder.ui.compose.feedarticle.formatArticleDate
import com.nononsenseapps.jsonfeed.filterLegacyTlsProtocols
import org.junit.After
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import java.io.IOException
import java.time.LocalDate
import java.time.ZoneId
import java.time.ZonedDateTime
import java.util.Locale
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertFalse
import kotlin.test.assertTrue
````

#### `app/src/androidTest/java/com/nononsenseapps/feeder/DateFormattingTest.kt` — `TLS protocol filtering tests`

````kotlin
    @Test
    fun legacyTlsProtocolsAreRemovedWhileSupportedAndFutureProtocolsRemainEnabled() {
        val filteredProtocols =
            filterLegacyTlsProtocols(
                arrayOf(
                    "SSL",
                    "SSLv2Hello",
                    "SSLv3",
                    "sSlCustom",
                    "TLSv1",
                    "TLSv1.0",
                    "TLSv1.1",
                    "TLSv1.2",
                    "TLSv1.3",
                    "TLSv9.0",
                ),
            )

        assertEquals(listOf("TLSv1.2", "TLSv1.3", "TLSv9.0"), filteredProtocols.toList())
    }

    @Test
    fun legacyTlsProtocolFilteringFailsClosedWhenNothingAcceptableRemains() {
        assertFailsWith<IOException> {
            filterLegacyTlsProtocols(
                arrayOf("SSLv3", "TLSv1", "TLSv1.0", "TLSv1.1"),
            )
        }
    }

    private fun setTimeFormat(value: String?) {
        val command =
            if (value == null) {
                "settings delete system ${Settings.System.TIME_12_24}"
            } else {
                "settings put system ${Settings.System.TIME_12_24} $value"
            }
        val output = InstrumentationRegistry.getInstrumentation().uiAutomation.executeShellCommand(command)
        ParcelFileDescriptor.AutoCloseInputStream(output).use { it.readBytes() }
    }
````

### Unified diff

````diff
diff --git a/app/src/androidTest/java/com/nononsenseapps/feeder/DateFormattingTest.kt b/app/src/androidTest/java/com/nononsenseapps/feeder/DateFormattingTest.kt
index 1be4ffc..d53eefd 100644
--- a/app/src/androidTest/java/com/nononsenseapps/feeder/DateFormattingTest.kt
+++ b/app/src/androidTest/java/com/nononsenseapps/feeder/DateFormattingTest.kt
@@ -9,15 +9,18 @@ import androidx.test.ext.junit.runners.AndroidJUnit4
 import androidx.test.platform.app.InstrumentationRegistry
 import com.nononsenseapps.feeder.archmodel.formatForFeed
 import com.nononsenseapps.feeder.ui.compose.feedarticle.formatArticleDate
+import com.nononsenseapps.jsonfeed.filterLegacyTlsProtocols
 import org.junit.After
 import org.junit.Before
 import org.junit.Test
 import org.junit.runner.RunWith
+import java.io.IOException
 import java.time.LocalDate
 import java.time.ZoneId
 import java.time.ZonedDateTime
 import java.util.Locale
 import kotlin.test.assertEquals
+import kotlin.test.assertFailsWith
 import kotlin.test.assertFalse
 import kotlin.test.assertTrue
 
@@ -79,6 +82,36 @@ class DateFormattingTest {
         assertEquals("", formatArticleDate(context, null, zoneId))
     }
 
+    @Test
+    fun legacyTlsProtocolsAreRemovedWhileSupportedAndFutureProtocolsRemainEnabled() {
+        val filteredProtocols =
+            filterLegacyTlsProtocols(
+                arrayOf(
+                    "SSL",
+                    "SSLv2Hello",
+                    "SSLv3",
+                    "sSlCustom",
+                    "TLSv1",
+                    "TLSv1.0",
+                    "TLSv1.1",
+                    "TLSv1.2",
+                    "TLSv1.3",
+                    "TLSv9.0",
+                ),
+            )
+
+        assertEquals(listOf("TLSv1.2", "TLSv1.3", "TLSv9.0"), filteredProtocols.toList())
+    }
+
+    @Test
+    fun legacyTlsProtocolFilteringFailsClosedWhenNothingAcceptableRemains() {
+        assertFailsWith<IOException> {
+            filterLegacyTlsProtocols(
+                arrayOf("SSLv3", "TLSv1", "TLSv1.0", "TLSv1.1"),
+            )
+        }
+    }
+
     private fun setTimeFormat(value: String?) {
         val command =
             if (value == null) {
diff --git a/app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt b/app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt
index 3c66965..70ebd66 100644
--- a/app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt
+++ b/app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt
@@ -1,11 +1,16 @@
 package com.nononsenseapps.jsonfeed
 
 import okhttp3.OkHttpClient
+import java.io.IOException
+import java.net.InetAddress
+import java.net.Socket
 import java.security.KeyManagementException
 import java.security.NoSuchAlgorithmException
 import java.security.cert.X509Certificate
 import javax.net.ssl.HostnameVerifier
 import javax.net.ssl.SSLContext
+import javax.net.ssl.SSLSocket
+import javax.net.ssl.SSLSocketFactory
 import javax.net.ssl.TrustManager
 import javax.net.ssl.X509TrustManager
 
@@ -30,7 +35,7 @@ fun OkHttpClient.Builder.trustAllCerts() {
 
         val sslContext = SSLContext.getInstance("TLS")
         sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
-        val sslSocketFactory = sslContext.socketFactory
+        val sslSocketFactory = ProtocolFilteringSslSocketFactory(sslContext.socketFactory)
 
         sslSocketFactory(sslSocketFactory, trustManager)
             .hostnameVerifier(HostnameVerifier { _, _ -> true })
@@ -40,3 +45,72 @@ fun OkHttpClient.Builder.trustAllCerts() {
         // ignore
     }
 }
+
+internal fun filterLegacyTlsProtocols(enabledProtocols: Array<String>): Array<String> {
+    val filteredProtocols = enabledProtocols.filterNot(::isLegacyTlsProtocol).toTypedArray()
+    if (filteredProtocols.isEmpty()) {
+        throw IOException("No acceptable TLS protocols remain enabled")
+    }
+    return filteredProtocols
+}
+
+private fun isLegacyTlsProtocol(protocol: String): Boolean =
+    protocol.startsWith(prefix = "SSL", ignoreCase = true) ||
+        protocol.equals("TLSv1", ignoreCase = true) ||
+        protocol.equals("TLSv1.0", ignoreCase = true) ||
+        protocol.equals("TLSv1.1", ignoreCase = true)
+
+private class ProtocolFilteringSslSocketFactory(
+    private val delegate: SSLSocketFactory,
+) : SSLSocketFactory() {
+    override fun getDefaultCipherSuites(): Array<String> = delegate.defaultCipherSuites
+
+    override fun getSupportedCipherSuites(): Array<String> = delegate.supportedCipherSuites
+
+    @Throws(IOException::class)
+    override fun createSocket(): Socket = configure(delegate.createSocket())
+
+    @Throws(IOException::class)
+    override fun createSocket(host: String, port: Int): Socket =
+        configure(delegate.createSocket(host, port))
+
+    @Throws(IOException::class)
+    override fun createSocket(
+        host: String,
+        port: Int,
+        localHost: InetAddress,
+        localPort: Int,
+    ): Socket = configure(delegate.createSocket(host, port, localHost, localPort))
+
+    @Throws(IOException::class)
+    override fun createSocket(host: InetAddress, port: Int): Socket =
+        configure(delegate.createSocket(host, port))
+
+    @Throws(IOException::class)
+    override fun createSocket(
+        address: InetAddress,
+        port: Int,
+        localAddress: InetAddress,
+        localPort: Int,
+    ): Socket = configure(delegate.createSocket(address, port, localAddress, localPort))
+
+    @Throws(IOException::class)
+    override fun createSocket(socket: Socket, host: String, port: Int, autoClose: Boolean): Socket =
+        configure(delegate.createSocket(socket, host, port, autoClose))
+
+    private fun configure(socket: Socket): Socket {
+        if (socket is SSLSocket) {
+            try {
+                socket.enabledProtocols = filterLegacyTlsProtocols(socket.enabledProtocols)
+            } catch (e: IOException) {
+                try {
+                    socket.close()
+                } catch (_: IOException) {
+                    // Preserve the protocol-filtering failure.
+                }
+                throw e
+            }
+        }
+        return socket
+    }
+}
\ No newline at end of file
````
