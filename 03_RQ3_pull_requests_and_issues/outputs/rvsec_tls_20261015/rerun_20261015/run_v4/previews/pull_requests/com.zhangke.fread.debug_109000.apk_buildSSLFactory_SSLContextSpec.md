<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use TLS for the global HTTP client

**Repository:** `0xZhangKe/Fread`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `bd1f7e158735` |
| Solution revision | `000a310385` |
| Preview status | `READY_FOR_PUBLICATION` |
| Manual review required | `no` |
| Auto-apply allowed | `yes` |
| Publication allowed by analysis | `yes` |
| Build validation | `success` |
| Commit | `a623d39e5f8586656bc596738bf48570a8132c51` |

**An earlier run already published a pull request for this finding: https://github.com/0xZhangKe/Fread/pull/168.** Publishing this revision would open a second one, so it is refused unless `--allow-duplicate-pr` is passed. Update the existing pull request instead.

**Notes before approving** (for you; not part of the pull request):

- No behaviour review: the single_method fix path has no behaviour review; a rerun will not add one. Read the whole diff.

This artifact is marked ready for publication.

---

I found that `buildSSLFactory` creates an `SSL` context and overrides its protocols with `SSLv3`. The `SSLContextSpec` usage rule accepts `TLSV1.2`, `TLSV1.3`, and `TLS`, so the current setup does not follow that rule.

I changed the context to `TLS` and removed the `SSLv3` protocol override. This keeps the existing trust-manager setup intact while using an accepted TLS context.

OkHttp 4.12.0 already negotiates only TLS 1.2 and 1.3 by default, so no protocol filter was added.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

<details>
<summary>Original method</summary>

````kotlin
    private fun buildSSLFactory(): Pair<SSLSocketFactory, X509TrustManager> {
        val trustManagerFactory =
            TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm())
        trustManagerFactory.init(null as KeyStore?)
        val trustManagers = trustManagerFactory.trustManagers
        check(!(trustManagers.size != 1 || trustManagers[0] !is X509TrustManager)) {
            "Unexpected default trust managers:" + Arrays.toString(trustManagers)
        }
        val trustManager = trustManagers[0] as X509TrustManager
        val sslContext = SSLContext.getInstance("SSL")
        sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
        sslContext.defaultSSLParameters.protocols = arrayOf("SSLv3")
        val sslSocketFactory = sslContext.socketFactory
        return Pair(sslSocketFactory, trustManager)
    }
````

</details>

### Corrected method

````kotlin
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
        val sslSocketFactory = sslContext.socketFactory
        return Pair(sslSocketFactory, trustManager)
    }
````

### Unified diff

````diff
diff --git a/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt b/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
index c5d4632..d2fedb7 100644
--- a/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
+++ b/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
@@ -54,9 +54,8 @@ object GlobalOkHttpClient {
             "Unexpected default trust managers:" + Arrays.toString(trustManagers)
         }
         val trustManager = trustManagers[0] as X509TrustManager
-        val sslContext = SSLContext.getInstance("SSL")
+        val sslContext = SSLContext.getInstance("TLS")
         sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
-        sslContext.defaultSSLParameters.protocols = arrayOf("SSLv3")
         val sslSocketFactory = sslContext.socketFactory
         return Pair(sslSocketFactory, trustManager)
     }
````
