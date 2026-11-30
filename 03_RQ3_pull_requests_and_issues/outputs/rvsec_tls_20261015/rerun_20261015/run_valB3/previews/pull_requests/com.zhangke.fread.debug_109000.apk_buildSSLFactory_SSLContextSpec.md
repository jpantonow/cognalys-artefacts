<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Select TLS for the OkHttp SSL context

**Repository:** `0xZhangKe/Fread`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `bd1f7e158735` |
| Solution revision | `5315efe17a` |
| Preview status | `READY_FOR_PUBLICATION` |
| Manual review required | `no` |
| Auto-apply allowed | `yes` |
| Publication allowed by analysis | `yes` |
| Build validation | `success` |
| Commit | `c0f263f280838fa2e8260871d2da139380a4fe21` |

**An earlier run already published a pull request for this finding: https://github.com/0xZhangKe/Fread/pull/168.** Publishing this revision would open a second one, so it is refused unless `--allow-duplicate-pr` is passed. Update the existing pull request instead.

This artifact is marked ready for publication.

---

In `GlobalOkHttpClient.buildSSLFactory`, the client builds a socket factory with the default trust manager using `SSL` and sets `SSLv3` on a copy of the context’s default parameters. RVSec reported that `SSLContext.getInstance("SSL")` does not match its rule, which accepts `TLSV1.2`, `TLSV1.3`, or `TLS`.

I switch the context selector to `TLS`, remove the ineffective assignment, and rename the private factory and its caller’s local variable. Removing the assignment also resolves the reported `SSLParameters.setProtocols` finding in `buildSSLFactory`. On Android, `SSL` and `TLS` select the same provider context.

OkHttp 4.12.0 already negotiates only TLS 1.2 and 1.3 by default, so no protocol filter was added.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt` — `GlobalOkHttpClient.createBuilder`

````kotlin
    private fun createBuilder(): OkHttpClient.Builder {
        val tls = buildTlsSocketFactoryAndTrustManager()
        val builder = OkHttpClient().newBuilder()
            .connectTimeout(TIMEOUT, TimeUnit.SECONDS)
            .readTimeout(TIMEOUT, TimeUnit.SECONDS)
            .writeTimeout(TIMEOUT, TimeUnit.SECONDS)
            .sslSocketFactory(tls.first, tls.second)
            .hostnameVerifier { _, _ -> true }
        ifDebugging {
            builder.addInterceptor(
                HttpLoggingInterceptor(HttpLoggingInterceptor.Logger.DEFAULT)
                    .setLevel(HttpLoggingInterceptor.Level.BODY)
            )
        }
        thirdPartInterceptors.forEach {
            Log.d("GlobalOkHttpClient", "add $it")
            builder.addInterceptor(it)
        }
        return builder
    }
````

#### `framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt` — `GlobalOkHttpClient.buildSSLFactory`

````kotlin
    @SuppressLint("TrustAllX509TrustManager", "CustomX509TrustManager")
    private fun buildTlsSocketFactoryAndTrustManager(): Pair<SSLSocketFactory, X509TrustManager> {
        val trustManagerFactory =
            TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm())
        trustManagerFactory.init(null as KeyStore?)
        val trustManagers = trustManagerFactory.trustManagers
        check(!(trustManagers.size != 1 || trustManagers[0] !is X509TrustManager)) {
            "Unexpected default trust managers:" + Arrays.toString(trustManagers)
        }
        val trustManager = trustManagers[0] as X509TrustManager
        val tlsContext = SSLContext.getInstance("TLS")
        tlsContext.init(null, arrayOf<TrustManager>(trustManager), null)
        val tlsSocketFactory = tlsContext.socketFactory
        return Pair(tlsSocketFactory, trustManager)
    }
````

### Unified diff

````diff
diff --git a/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt b/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
index c5d4632..49d2041 100644
--- a/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
+++ b/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
@@ -24,12 +24,12 @@ object GlobalOkHttpClient {
     }
 
     private fun createBuilder(): OkHttpClient.Builder {
-        val ssl = buildSSLFactory()
+        val tls = buildTlsSocketFactoryAndTrustManager()
         val builder = OkHttpClient().newBuilder()
             .connectTimeout(TIMEOUT, TimeUnit.SECONDS)
             .readTimeout(TIMEOUT, TimeUnit.SECONDS)
             .writeTimeout(TIMEOUT, TimeUnit.SECONDS)
-            .sslSocketFactory(ssl.first, ssl.second)
+            .sslSocketFactory(tls.first, tls.second)
             .hostnameVerifier { _, _ -> true }
         ifDebugging {
             builder.addInterceptor(
@@ -45,7 +45,7 @@ object GlobalOkHttpClient {
     }
 
     @SuppressLint("TrustAllX509TrustManager", "CustomX509TrustManager")
-    private fun buildSSLFactory(): Pair<SSLSocketFactory, X509TrustManager> {
+    private fun buildTlsSocketFactoryAndTrustManager(): Pair<SSLSocketFactory, X509TrustManager> {
         val trustManagerFactory =
             TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm())
         trustManagerFactory.init(null as KeyStore?)
@@ -54,10 +54,9 @@ object GlobalOkHttpClient {
             "Unexpected default trust managers:" + Arrays.toString(trustManagers)
         }
         val trustManager = trustManagers[0] as X509TrustManager
-        val sslContext = SSLContext.getInstance("SSL")
-        sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
-        sslContext.defaultSSLParameters.protocols = arrayOf("SSLv3")
-        val sslSocketFactory = sslContext.socketFactory
-        return Pair(sslSocketFactory, trustManager)
+        val tlsContext = SSLContext.getInstance("TLS")
+        tlsContext.init(null, arrayOf<TrustManager>(trustManager), null)
+        val tlsSocketFactory = tlsContext.socketFactory
+        return Pair(tlsSocketFactory, trustManager)
     }
 }
\ No newline at end of file
````
