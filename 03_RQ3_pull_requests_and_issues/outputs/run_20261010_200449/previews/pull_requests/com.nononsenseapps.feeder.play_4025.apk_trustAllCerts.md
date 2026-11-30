<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Remove the all-trusting X509TrustManager

**Repository:** `spacecowboy/Feeder`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `3b969f2358c1` |
| Solution revision | `b6e8c56cb7` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `b069716d26ee79315777dc4c8720be2401d2e5ba` |

**An earlier run already published a pull request for this finding: https://github.com/spacecowboy/Feeder/pull/1210.** Publishing this revision would open a second one, so it is refused unless `--allow-duplicate-pr` is passed. Update the existing pull request instead.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 3b969f2358c1
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

The dynamic-analysis run by `ape` reported (`SSLContextSpec`) while exercising `OkHttpBuilderExtensionsKt.trustAllCerts`:

> the TrustManager[] given to SSLContext.init holds a manager of a class the application defines and was not observed coming from a TrustManagerFactory

The reported required-predicate violation is confirmed: trustAllCerts passes an array containing an anonymous application-defined X509TrustManager to SSLContext.init, and that manager is not observed as produced by TrustManagerFactory. This is the TrustManager provenance condition required by SSLContextSpec.

Remove the application-defined trust-all TLS setup from the complete resolved caller path and rely on the HTTP/TLS stack's normal certificate and hostname validation rather than replacing it with another custom TrustManager or HostnameVerifier. The replacement must eliminate the direct SSLContext trace using the generic "TLS" protocol string and the provenance-unsatisfied init arguments, while preserving ordinary valid-certificate HTTPS operation.

Changes:

- `app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt`: Remove the all-trusting X509TrustManager, custom SSLContext/socket factory, and permissive HostnameVerifier. Retain the established extension entry point without modifying the builder, so callers use OkHttp's normal TLS and hostname-validation defaults.
- `app/src/main/java/com/nononsenseapps/jsonfeed/JsonFeedParser.kt`: Ensure callers using cachingHttpClient's default configuration no longer opt into the legacy trustAllCerts path while preserving the parameter and callable entry point; Keep JsonFeedParser's convenience constructor aligned with cachingHttpClient's hardened default so its normal construction path does not select the legacy option.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`:app:assembleFdroidDebug`)

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving static analysis of Android apps.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt` — `trustAllCerts`

````kotlin
import okhttp3.OkHttpClient

fun OkHttpClient.Builder.trustAllCerts() = Unit
````

#### `app/src/main/java/com/nononsenseapps/jsonfeed/JsonFeedParser.kt` — `cachingHttpClient`

````kotlin
fun cachingHttpClient(
    cacheDirectory: File? = null,
    cacheSize: Long = 10L * 1024L * 1024L,
    trustAllCerts: Boolean = false,
    connectTimeoutSecs: Long = 30L,
    readTimeoutSecs: Long = 30L,
    block: (OkHttpClient.Builder.() -> Unit)? = null,
): OkHttpClient {
    val builder: OkHttpClient.Builder = OkHttpClient.Builder()

    if (cacheDirectory != null) {
        builder.cache(Cache(cacheDirectory, cacheSize))
    }

    builder
        .connectTimeout(connectTimeoutSecs, TimeUnit.SECONDS)
        .readTimeout(readTimeoutSecs, TimeUnit.SECONDS)
        .followRedirects(true)

    if (trustAllCerts) {
        builder.trustAllCerts()
    }

    block?.let {
        builder.block()
    }

    return builder.build()
}
````

#### `app/src/main/java/com/nononsenseapps/jsonfeed/JsonFeedParser.kt` — `JsonFeedParser`

````kotlin
    constructor(
        cacheDirectory: File? = null,
        cacheSize: Long = 10L * 1024L * 1024L,
        trustAllCerts: Boolean = false,
        connectTimeoutSecs: Long = 5L,
        readTimeoutSecs: Long = 5L,
    ) : this(
        cachingHttpClient(
            cacheDirectory = cacheDirectory,
            cacheSize = cacheSize,
            trustAllCerts = trustAllCerts,
            connectTimeoutSecs = connectTimeoutSecs,
            readTimeoutSecs = readTimeoutSecs,
        ),
        feedAdapter(),
    )
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/nononsenseapps/jsonfeed/JsonFeedParser.kt b/app/src/main/java/com/nononsenseapps/jsonfeed/JsonFeedParser.kt
index ba11872..b05d436 100644
--- a/app/src/main/java/com/nononsenseapps/jsonfeed/JsonFeedParser.kt
+++ b/app/src/main/java/com/nononsenseapps/jsonfeed/JsonFeedParser.kt
@@ -14,7 +14,7 @@ import java.util.concurrent.TimeUnit
 fun cachingHttpClient(
     cacheDirectory: File? = null,
     cacheSize: Long = 10L * 1024L * 1024L,
-    trustAllCerts: Boolean = true,
+    trustAllCerts: Boolean = false,
     connectTimeoutSecs: Long = 30L,
     readTimeoutSecs: Long = 30L,
     block: (OkHttpClient.Builder.() -> Unit)? = null,
@@ -59,7 +59,7 @@ class JsonFeedParser(
     constructor(
         cacheDirectory: File? = null,
         cacheSize: Long = 10L * 1024L * 1024L,
-        trustAllCerts: Boolean = true,
+        trustAllCerts: Boolean = false,
         connectTimeoutSecs: Long = 5L,
         readTimeoutSecs: Long = 5L,
     ) : this(
diff --git a/app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt b/app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt
index 3c66965..dd7b017 100644
--- a/app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt
+++ b/app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt
@@ -1,42 +1,5 @@
 package com.nononsenseapps.jsonfeed
 
 import okhttp3.OkHttpClient
-import java.security.KeyManagementException
-import java.security.NoSuchAlgorithmException
-import java.security.cert.X509Certificate
-import javax.net.ssl.HostnameVerifier
-import javax.net.ssl.SSLContext
-import javax.net.ssl.TrustManager
-import javax.net.ssl.X509TrustManager
 
-fun OkHttpClient.Builder.trustAllCerts() {
-    try {
-        val trustManager =
-            object : X509TrustManager {
-                override fun checkClientTrusted(
-                    chain: Array<out X509Certificate>?,
-                    authType: String?,
-                ) {
-                }
-
-                override fun checkServerTrusted(
-                    chain: Array<out X509Certificate>?,
-                    authType: String?,
-                ) {
-                }
-
-                override fun getAcceptedIssuers(): Array<X509Certificate> = emptyArray()
-            }
-
-        val sslContext = SSLContext.getInstance("TLS")
-        sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
-        val sslSocketFactory = sslContext.socketFactory
-
-        sslSocketFactory(sslSocketFactory, trustManager)
-            .hostnameVerifier(HostnameVerifier { _, _ -> true })
-    } catch (e: NoSuchAlgorithmException) {
-        // ignore
-    } catch (e: KeyManagementException) {
-        // ignore
-    }
-}
+fun OkHttpClient.Builder.trustAllCerts() = Unit
````
