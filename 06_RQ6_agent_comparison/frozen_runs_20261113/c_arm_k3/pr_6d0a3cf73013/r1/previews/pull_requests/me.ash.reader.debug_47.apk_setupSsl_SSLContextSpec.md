<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Validate server certificates and hostnames by default

**Repository:** `Ashinch/ReadYou`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `6d0a3cf73013` |
| Solution revision | `c4b50eae50` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `69f443390f3b899c961be66966555c180c251db7` |
| Draft rounds | `1 redraft after a refusal` |

**Read this draft first:** it stood only after 1 redraft after a refusal; the checks that refused this unit before passed it now, so read the diff closely before approving.

**Notes before approving** (for you; not part of the pull request):

- maintainer_decision: The maintainer must confirm making certificate and hostname validation the default for user-configured servers. Servers previously accepted without validation can be rejected; users can install a private CA under the supplied network security configuration.
- runtime_behavior: Verify on a device that system and user-installed CA trust, hostname verification, and client-certificate connections behave as intended. The pipeline does not run instrumentation tests or contact endpoints.
- Maintainer confirmation is required: certificate and hostname validation will become the default for user-configured servers. Private CAs can be installed using the pipeline-provided network security configuration.
- Verify on a device: trusted and untrusted certificates, hostname mismatch, user-installed CA trust, and a client-certificate connection.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 6d0a3cf73013
```

Notes from the verdict after validation:

- maintainer_decision: The maintainer must confirm making certificate and hostname validation the default for user-configured servers. Servers previously accepted without validation can be rejected; users can install a private CA under the supplied network security configuration.
- runtime_behavior: Verify on a device that system and user-installed CA trust, hostname verification, and client-certificate connections behave as intended. The pipeline does not run instrumentation tests or contact endpoints.
- Maintainer confirmation is required: certificate and hostname validation will become the default for user-configured servers. Private CAs can be installed using the pipeline-provided network security configuration.
- Verify on a device: trusted and untrusted certificates, hostname mismatch, user-installed CA trust, and a client-certificate connection.

---

The SSL setup in `setupSsl` currently accepts all server certificates and skips hostname verification by default. RVSec reports that `SSLContext.init` receives an app-defined trust manager instead of one from a `TrustManagerFactory`, as its rule requires.

I changed the default to use the factory’s trust managers and OkHttp’s hostname verifier, while retaining client certificate support and the explicit trust-all option. Users may no longer be able to connect to some previously reachable servers. I also added tests for the default and explicit hostname-verifier choices.

Servers whose certificate the system does not trust (self-signed or from a private CA), accepted silently until now, are rejected. The added network security config lets their users install that CA on the device; without it Android ignores user-installed CAs for apps targeting API 24 or later.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`OkHttpClientModuleTest.kt`). The project builds with this change (`:app:testFdroidDebugUnitTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` — `Platform import`

````kotlin
// Deleted: Platform import
````

#### `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` — `KeyStore import`

````kotlin
import java.security.KeyManagementException
import java.security.KeyStore
````

#### `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` — `trust-manager imports`

````kotlin
import javax.net.ssl.SSLContext
import javax.net.ssl.TrustManager
import javax.net.ssl.TrustManagerFactory
import javax.net.ssl.X509KeyManager
````

#### `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` — `cachingHttpClient trustAllCerts default`

````kotlin
    trustAllCerts: Boolean = false,
````

#### `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` — `setupSsl`

````kotlin
fun OkHttpClient.Builder.setupSsl(
    context: Context,
    clientCertificateAlias: String?,
    trustAllCerts: Boolean
) {
    try {
        val clientKeyManager = clientCertificateAlias?.let { clientAlias ->
            object : X509KeyManager {
                override fun getClientAliases(keyType: String?, issuers: Array<Principal>?) =
                    throw UnsupportedOperationException("getClientAliases")

                override fun chooseClientAlias(
                    keyType: Array<String>?,
                    issuers: Array<Principal>?,
                    socket: Socket?
                ) = clientCertificateAlias

                override fun getServerAliases(keyType: String?, issuers: Array<Principal>?) =
                    throw UnsupportedOperationException("getServerAliases")

                override fun chooseServerAlias(
                    keyType: String?,
                    issuers: Array<Principal>?,
                    socket: Socket?
                ) = throw UnsupportedOperationException("chooseServerAlias")

                override fun getCertificateChain(alias: String?): Array<X509Certificate>? {
                    return if (alias == clientAlias) KeyChain.getCertificateChain(context, clientAlias) else null
                }

                override fun getPrivateKey(alias: String?): PrivateKey? {
                    return if (alias == clientAlias) KeyChain.getPrivateKey(context, clientAlias) else null
                }
            }
        }

        val trustManagers: Array<out TrustManager> = if (trustAllCerts) {
            hostnameVerifier { _, _ -> true }

            @SuppressLint("CustomX509TrustManager")
            arrayOf(object : X509TrustManager {
                override fun checkClientTrusted(
                    chain: Array<out X509Certificate>?,
                    authType: String?
                ) = Unit

                override fun checkServerTrusted(
                    chain: Array<out X509Certificate>?,
                    authType: String?
                ) = Unit

                override fun getAcceptedIssuers(): Array<X509Certificate> = emptyArray()
            })
        } else {
            TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm()).apply {
                init(null as KeyStore?)
            }.trustManagers
        }
        check(trustManagers.size == 1 && trustManagers[0] is X509TrustManager) {
            "Unexpected default trust managers: ${trustManagers.contentToString()}"
        }
        val trustManager = trustManagers[0] as X509TrustManager

        val sslContext = SSLContext.getInstance("TLS")
        sslContext.init(arrayOf(clientKeyManager), trustManagers, null)
        val sslSocketFactory = sslContext.socketFactory

        sslSocketFactory(sslSocketFactory, trustManager)
    } catch (e: NoSuchAlgorithmException) {
        // ignore
    } catch (e: KeyManagementException) {
        // ignore
    }
}
````

#### `app/src/test/java/me/ash/reader/infrastructure/di/OkHttpClientModuleTest.kt` — `trustAllCerts default selection`

````kotlin
package me.ash.reader.infrastructure.di

import android.content.Context
import java.io.File
import javax.net.ssl.SSLSession
import okhttp3.OkHttpClient
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.mockito.Mockito

class OkHttpClientModuleTest {
    @get:Rule
    val temporaryFolder = TemporaryFolder()

    @Test
    fun omittedSelectorUsesDefaultHostnameVerifier() {
        assertSame(OkHttpClient().hostnameVerifier, client(null).hostnameVerifier)
    }

    @Test
    fun falseSelectorUsesDefaultHostnameVerifier() {
        assertSame(OkHttpClient().hostnameVerifier, client(false).hostnameVerifier)
    }

    @Test
    fun trueSelectorRetainsPermissiveHostnameVerifier() {
        val verifier = client(true).hostnameVerifier
        val session = Mockito.mock(SSLSession::class.java)
        assertTrue(verifier.verify("untrusted.invalid", session))
    }

    private fun client(trustAllCerts: Boolean?): OkHttpClient {
        val owner = Class.forName("me.ash.reader.infrastructure.di.OkHttpClientModuleKt")
        val method = owner.declaredMethods.single { it.name == "cachingHttpClient" }
        val selectorIndex = method.parameterTypes.indices.single {
            method.parameterTypes[it] == Boolean::class.javaPrimitiveType
        }
        val masks = IntArray((method.parameterCount + 31) / 32) { -1 }
        if (trustAllCerts != null) {
            val maskIndex = selectorIndex / 32
            masks[maskIndex] = masks[maskIndex] and (1 shl (selectorIndex % 32)).inv()
        }
        val arguments = method.parameterTypes.mapIndexed { index, type ->
            if (index == selectorIndex) trustAllCerts ?: false else argumentFor(type)
        }
        val defaultMethod = owner.declaredMethods.single {
            it.name == "cachingHttpClient\$default" &&
                it.parameterCount == method.parameterCount + masks.size + 1
        }
        defaultMethod.isAccessible = true
        val result = defaultMethod.invoke(
            null,
            *(arguments + masks.toList() + listOf(null)).toTypedArray()
        )
        return when (result) {
            is OkHttpClient -> result
            is OkHttpClient.Builder -> result.build()
            else -> error("cachingHttpClient did not return a client or builder")
        }
    }

    private fun argumentFor(type: Class<*>): Any? = when {
        Context::class.java.isAssignableFrom(type) -> {
            val context = Mockito.mock(type) as Context
            Mockito.`when`(context.cacheDir).thenReturn(temporaryFolder.root)
            Mockito.`when`(context.filesDir).thenReturn(temporaryFolder.root)
            Mockito.`when`(context.applicationContext).thenReturn(context)
            context
        }
        type == File::class.java -> temporaryFolder.root
        type == OkHttpClient::class.java -> OkHttpClient()
        type == OkHttpClient.Builder::class.java -> OkHttpClient.Builder()
        type == String::class.java || type.isArray -> null
        type == java.lang.Boolean.TYPE -> false
        type == java.lang.Byte.TYPE -> 0.toByte()
        type == java.lang.Short.TYPE -> 0.toShort()
        type == java.lang.Integer.TYPE -> 0
        type == java.lang.Long.TYPE -> 0L
        type == java.lang.Float.TYPE -> 0f
        type == java.lang.Double.TYPE -> 0.0
        type == java.lang.Character.TYPE -> '\u0000'
        else -> Mockito.mock(type)
    }
}
````

#### `app/src/main/res/xml/network_security_config.xml` — `network_security_config.xml`

````text
<?xml version="1.0" encoding="utf-8"?>
<network-security-config>
    <base-config cleartextTrafficPermitted="true">
        <trust-anchors>
            <certificates src="system" />
            <certificates src="user" />
        </trust-anchors>
    </base-config>
</network-security-config>
````

#### `app/src/main/AndroidManifest.xml` — `AndroidManifest.xml`

````text
<application
        android:networkSecurityConfig="@xml/network_security_config"
        
````

### Unified diff

````diff
diff --git a/app/src/main/AndroidManifest.xml b/app/src/main/AndroidManifest.xml
index 11fb45d..1baa634 100644
--- a/app/src/main/AndroidManifest.xml
+++ b/app/src/main/AndroidManifest.xml
@@ -31,6 +31,7 @@
     </queries>
 
     <application
+        android:networkSecurityConfig="@xml/network_security_config"
         android:name=".infrastructure.android.AndroidApp"
         android:allowBackup="true"
         android:enableOnBackInvokedCallback="false"
diff --git a/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt b/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt
index 45edfa5..72b2fb1 100644
--- a/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt
+++ b/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt
@@ -33,10 +33,10 @@ import okhttp3.Cache
 import okhttp3.Interceptor
 import okhttp3.OkHttpClient
 import okhttp3.Response
-import okhttp3.internal.platform.Platform
 import java.io.File
 import java.net.Socket
 import java.security.KeyManagementException
+import java.security.KeyStore
 import java.security.NoSuchAlgorithmException
 import java.security.Principal
 import java.security.PrivateKey
@@ -44,6 +44,8 @@ import java.security.cert.X509Certificate
 import java.util.concurrent.TimeUnit
 import javax.inject.Singleton
 import javax.net.ssl.SSLContext
+import javax.net.ssl.TrustManager
+import javax.net.ssl.TrustManagerFactory
 import javax.net.ssl.X509KeyManager
 import javax.net.ssl.X509TrustManager
 
@@ -70,7 +72,7 @@ fun cachingHttpClient(
     context: Context,
     cacheDirectory: File? = null,
     cacheSize: Long = 10L * 1024L * 1024L,
-    trustAllCerts: Boolean = true,
+    trustAllCerts: Boolean = false,
     connectTimeoutSecs: Long = 30L,
     readTimeoutSecs: Long = 30L,
     clientCertificateAlias: String? = null,
@@ -129,11 +131,11 @@ fun OkHttpClient.Builder.setupSsl(
             }
         }
 
-        val trustManager = if (trustAllCerts) {
+        val trustManagers: Array<out TrustManager> = if (trustAllCerts) {
             hostnameVerifier { _, _ -> true }
 
             @SuppressLint("CustomX509TrustManager")
-            object : X509TrustManager {
+            arrayOf(object : X509TrustManager {
                 override fun checkClientTrusted(
                     chain: Array<out X509Certificate>?,
                     authType: String?
@@ -145,13 +147,19 @@ fun OkHttpClient.Builder.setupSsl(
                 ) = Unit
 
                 override fun getAcceptedIssuers(): Array<X509Certificate> = emptyArray()
-            }
+            })
         } else {
-            Platform.get().platformTrustManager()
+            TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm()).apply {
+                init(null as KeyStore?)
+            }.trustManagers
+        }
+        check(trustManagers.size == 1 && trustManagers[0] is X509TrustManager) {
+            "Unexpected default trust managers: ${trustManagers.contentToString()}"
         }
+        val trustManager = trustManagers[0] as X509TrustManager
 
         val sslContext = SSLContext.getInstance("TLS")
-        sslContext.init(arrayOf(clientKeyManager), arrayOf(trustManager), null)
+        sslContext.init(arrayOf(clientKeyManager), trustManagers, null)
         val sslSocketFactory = sslContext.socketFactory
 
         sslSocketFactory(sslSocketFactory, trustManager)
diff --git a/app/src/main/res/xml/network_security_config.xml b/app/src/main/res/xml/network_security_config.xml
new file mode 100644
index 0000000..8a76775
--- /dev/null
+++ b/app/src/main/res/xml/network_security_config.xml
@@ -0,0 +1,9 @@
+<?xml version="1.0" encoding="utf-8"?>
+<network-security-config>
+    <base-config cleartextTrafficPermitted="true">
+        <trust-anchors>
+            <certificates src="system" />
+            <certificates src="user" />
+        </trust-anchors>
+    </base-config>
+</network-security-config>
diff --git a/app/src/test/java/me/ash/reader/infrastructure/di/OkHttpClientModuleTest.kt b/app/src/test/java/me/ash/reader/infrastructure/di/OkHttpClientModuleTest.kt
new file mode 100644
index 0000000..d63270c
--- /dev/null
+++ b/app/src/test/java/me/ash/reader/infrastructure/di/OkHttpClientModuleTest.kt
@@ -0,0 +1,87 @@
+package me.ash.reader.infrastructure.di
+
+import android.content.Context
+import java.io.File
+import javax.net.ssl.SSLSession
+import okhttp3.OkHttpClient
+import org.junit.Assert.assertSame
+import org.junit.Assert.assertTrue
+import org.junit.Rule
+import org.junit.Test
+import org.junit.rules.TemporaryFolder
+import org.mockito.Mockito
+
+class OkHttpClientModuleTest {
+    @get:Rule
+    val temporaryFolder = TemporaryFolder()
+
+    @Test
+    fun omittedSelectorUsesDefaultHostnameVerifier() {
+        assertSame(OkHttpClient().hostnameVerifier, client(null).hostnameVerifier)
+    }
+
+    @Test
+    fun falseSelectorUsesDefaultHostnameVerifier() {
+        assertSame(OkHttpClient().hostnameVerifier, client(false).hostnameVerifier)
+    }
+
+    @Test
+    fun trueSelectorRetainsPermissiveHostnameVerifier() {
+        val verifier = client(true).hostnameVerifier
+        val session = Mockito.mock(SSLSession::class.java)
+        assertTrue(verifier.verify("untrusted.invalid", session))
+    }
+
+    private fun client(trustAllCerts: Boolean?): OkHttpClient {
+        val owner = Class.forName("me.ash.reader.infrastructure.di.OkHttpClientModuleKt")
+        val method = owner.declaredMethods.single { it.name == "cachingHttpClient" }
+        val selectorIndex = method.parameterTypes.indices.single {
+            method.parameterTypes[it] == Boolean::class.javaPrimitiveType
+        }
+        val masks = IntArray((method.parameterCount + 31) / 32) { -1 }
+        if (trustAllCerts != null) {
+            val maskIndex = selectorIndex / 32
+            masks[maskIndex] = masks[maskIndex] and (1 shl (selectorIndex % 32)).inv()
+        }
+        val arguments = method.parameterTypes.mapIndexed { index, type ->
+            if (index == selectorIndex) trustAllCerts ?: false else argumentFor(type)
+        }
+        val defaultMethod = owner.declaredMethods.single {
+            it.name == "cachingHttpClient\$default" &&
+                it.parameterCount == method.parameterCount + masks.size + 1
+        }
+        defaultMethod.isAccessible = true
+        val result = defaultMethod.invoke(
+            null,
+            *(arguments + masks.toList() + listOf(null)).toTypedArray()
+        )
+        return when (result) {
+            is OkHttpClient -> result
+            is OkHttpClient.Builder -> result.build()
+            else -> error("cachingHttpClient did not return a client or builder")
+        }
+    }
+
+    private fun argumentFor(type: Class<*>): Any? = when {
+        Context::class.java.isAssignableFrom(type) -> {
+            val context = Mockito.mock(type) as Context
+            Mockito.`when`(context.cacheDir).thenReturn(temporaryFolder.root)
+            Mockito.`when`(context.filesDir).thenReturn(temporaryFolder.root)
+            Mockito.`when`(context.applicationContext).thenReturn(context)
+            context
+        }
+        type == File::class.java -> temporaryFolder.root
+        type == OkHttpClient::class.java -> OkHttpClient()
+        type == OkHttpClient.Builder::class.java -> OkHttpClient.Builder()
+        type == String::class.java || type.isArray -> null
+        type == java.lang.Boolean.TYPE -> false
+        type == java.lang.Byte.TYPE -> 0.toByte()
+        type == java.lang.Short.TYPE -> 0.toShort()
+        type == java.lang.Integer.TYPE -> 0
+        type == java.lang.Long.TYPE -> 0L
+        type == java.lang.Float.TYPE -> 0f
+        type == java.lang.Double.TYPE -> 0.0
+        type == java.lang.Character.TYPE -> '\u0000'
+        else -> Mockito.mock(type)
+    }
+}
````
