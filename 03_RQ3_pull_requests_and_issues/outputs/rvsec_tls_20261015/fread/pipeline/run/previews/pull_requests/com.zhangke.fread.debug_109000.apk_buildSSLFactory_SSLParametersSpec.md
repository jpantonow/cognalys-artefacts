<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use TLSv1.2 for default SSL parameters

**Repository:** `0xZhangKe/Fread`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `8afabaab2f47` |
| Solution revision | `e545d5c905` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success_app_module_only` |
| Commit | `c3be9ff4f38db4f18e56c19c0c7a676a5bf271b2` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 8afabaab2f47
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

`buildSSLFactory` currently sets the default SSL parameters to `SSLv3`. This conflicts with the allowed protocol values, which are `TLSv1.2` and `TLSv1.3`.

I changed the configured protocol to `TLSv1.2`. The SSL context, trust-manager setup, returned socket factory, and method contract remain unchanged, so the change is limited to the default protocol selection.

`SSLParametersSpec` is the name of the specific usage rule that was checked.

## How was this tested?

- No automated test was added in this change
- [x] The patched module compiles successfully (`:framework:compileDebugSources`); the full multi-module build was not completed in this environment

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on static analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt` — `GlobalOkHttpClient.buildSSLFactory`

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
        val sslContext = SSLContext.getInstance("SSL")
        sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
        sslContext.defaultSSLParameters.protocols = arrayOf("TLSv1.2")
        val sslSocketFactory = sslContext.socketFactory
        return Pair(sslSocketFactory, trustManager)
    }
````

### Unified diff

````diff
diff --git a/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt b/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
index c5d4632..db1eb40 100644
--- a/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
+++ b/framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt
@@ -56,7 +56,7 @@ object GlobalOkHttpClient {
         val trustManager = trustManagers[0] as X509TrustManager
         val sslContext = SSLContext.getInstance("SSL")
         sslContext.init(null, arrayOf<TrustManager>(trustManager), null)
-        sslContext.defaultSSLParameters.protocols = arrayOf("SSLv3")
+        sslContext.defaultSSLParameters.protocols = arrayOf("TLSv1.2")
         val sslSocketFactory = sslContext.socketFactory
         return Pair(sslSocketFactory, trustManager)
     }
````
