<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use platform trust managers for OkHttp TLS

**Repository:** `Ashinch/ReadYou`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `6d0a3cf73013` |
| Solution revision | `5bfdfce772` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `49a50f9ee266a33162f8f08f913aac8c5efc510f` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 6d0a3cf73013
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

I found that `cachingHttpClient` defaulted to trusting all certificates, sending an app-defined trust manager that accepted every server chain and an always-true hostname verifier through `setupSsl`. This skipped the platform certificate and hostname checks instead of using trust managers from `TrustManagerFactory`.

I changed the default to secure validation and now run custom TLS setup only for client certificates. That setup initializes `TrustManagerFactory` with the platform default trust store, passes its trust managers to `SSLContext`, uses its X509 manager for OkHttp, and retains normal hostname verification. Client key-manager behavior and public signatures remain unchanged.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `SSLContextSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`:app:assembleFdroidDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` — `TLS imports`

````kotlin
import android.content.Context
import android.security.KeyChain
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import me.ash.reader.BuildConfig
import okhttp3.Cache
import okhttp3.Interceptor
import okhttp3.OkHttpClient
import okhttp3.Response
import java.io.File
import java.net.Socket
import java.security.KeyManagementException
import java.security.KeyStore
import java.security.NoSuchAlgorithmException
import java.security.Principal
import java.security.PrivateKey
import java.security.SecureRandom
import java.security.cert.X509Certificate
import java.util.concurrent.TimeUnit
import javax.inject.Singleton
import javax.net.ssl.SSLContext
import javax.net.ssl.TrustManagerFactory
import javax.net.ssl.X509KeyManager
import javax.net.ssl.X509TrustManager
````

#### `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` — `setupSsl and its in-file cachingHttpClient/default trustAllCerts handoff`

````kotlin
fun cachingHttpClient(
    context: Context,
    cacheDirectory: File? = null,
    cacheSize: Long = 10L * 1024L * 1024L,
    trustAllCerts: Boolean = false,
    connectTimeoutSecs: Long = 30L,
    readTimeoutSecs: Long = 30L,
    clientCertificateAlias: String? = null,
): OkHttpClient {
    val builder: OkHttpClient.Builder = OkHttpClient.Builder()

    if (cacheDirectory != null) {
        builder.cache(Cache(cacheDirectory, cacheSize))
    }

    builder
        .connectTimeout(connectTimeoutSecs, TimeUnit.SECONDS)
        .readTimeout(readTimeoutSecs, TimeUnit.SECONDS)
        .followRedirects(true)

    if (!clientCertificateAlias.isNullOrBlank()) {
        builder.setupSsl(context, clientCertificateAlias, trustAllCerts)
    }

    return builder.build()
}

@Suppress("UNUSED_PARAMETER")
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

        val trustManagerFactory = TrustManagerFactory.getInstance(
            TrustManagerFactory.getDefaultAlgorithm()
        )
        trustManagerFactory.init(null as KeyStore?)
        val trustManagers = trustManagerFactory.trustManagers
        val trustManager = trustManagers.filterIsInstance<X509TrustManager>().firstOrNull()
            ?: throw KeyManagementException("No X509TrustManager available from the default trust store")

        val sslContext = SSLContext.getInstance("TLS")
        sslContext.init(arrayOf(clientKeyManager), trustManagers, SecureRandom())
        val sslSocketFactory = sslContext.socketFactory

        sslSocketFactory(sslSocketFactory, trustManager)
    } catch (e: NoSuchAlgorithmException) {
        // ignore
    } catch (e: KeyManagementException) {
        // ignore
    }
}
````

### Unified diff

````diff
diff --git a/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt b/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt
index 45edfa5..ffe8a63 100644
--- a/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt
+++ b/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt
@@ -20,7 +20,6 @@
 
 package me.ash.reader.infrastructure.di
 
-import android.annotation.SuppressLint
 import android.content.Context
 import android.security.KeyChain
 import dagger.Module
@@ -33,17 +32,19 @@ import okhttp3.Cache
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
+import java.security.SecureRandom
 import java.security.cert.X509Certificate
 import java.util.concurrent.TimeUnit
 import javax.inject.Singleton
 import javax.net.ssl.SSLContext
+import javax.net.ssl.TrustManagerFactory
 import javax.net.ssl.X509KeyManager
 import javax.net.ssl.X509TrustManager
 
@@ -70,7 +71,7 @@ fun cachingHttpClient(
     context: Context,
     cacheDirectory: File? = null,
     cacheSize: Long = 10L * 1024L * 1024L,
-    trustAllCerts: Boolean = true,
+    trustAllCerts: Boolean = false,
     connectTimeoutSecs: Long = 30L,
     readTimeoutSecs: Long = 30L,
     clientCertificateAlias: String? = null,
@@ -86,13 +87,14 @@ fun cachingHttpClient(
         .readTimeout(readTimeoutSecs, TimeUnit.SECONDS)
         .followRedirects(true)
 
-    if (!clientCertificateAlias.isNullOrBlank() || trustAllCerts) {
+    if (!clientCertificateAlias.isNullOrBlank()) {
         builder.setupSsl(context, clientCertificateAlias, trustAllCerts)
     }
 
     return builder.build()
 }
 
+@Suppress("UNUSED_PARAMETER")
 fun OkHttpClient.Builder.setupSsl(
     context: Context,
     clientCertificateAlias: String?,
@@ -129,29 +131,16 @@ fun OkHttpClient.Builder.setupSsl(
             }
         }
 
-        val trustManager = if (trustAllCerts) {
-            hostnameVerifier { _, _ -> true }
-
-            @SuppressLint("CustomX509TrustManager")
-            object : X509TrustManager {
-                override fun checkClientTrusted(
-                    chain: Array<out X509Certificate>?,
-                    authType: String?
-                ) = Unit
-
-                override fun checkServerTrusted(
-                    chain: Array<out X509Certificate>?,
-                    authType: String?
-                ) = Unit
-
-                override fun getAcceptedIssuers(): Array<X509Certificate> = emptyArray()
-            }
-        } else {
-            Platform.get().platformTrustManager()
-        }
+        val trustManagerFactory = TrustManagerFactory.getInstance(
+            TrustManagerFactory.getDefaultAlgorithm()
+        )
+        trustManagerFactory.init(null as KeyStore?)
+        val trustManagers = trustManagerFactory.trustManagers
+        val trustManager = trustManagers.filterIsInstance<X509TrustManager>().firstOrNull()
+            ?: throw KeyManagementException("No X509TrustManager available from the default trust store")
 
         val sslContext = SSLContext.getInstance("TLS")
-        sslContext.init(arrayOf(clientKeyManager), arrayOf(trustManager), null)
+        sslContext.init(arrayOf(clientKeyManager), trustManagers, SecureRandom())
         val sslSocketFactory = sslContext.socketFactory
 
         sslSocketFactory(sslSocketFactory, trustManager)
````
