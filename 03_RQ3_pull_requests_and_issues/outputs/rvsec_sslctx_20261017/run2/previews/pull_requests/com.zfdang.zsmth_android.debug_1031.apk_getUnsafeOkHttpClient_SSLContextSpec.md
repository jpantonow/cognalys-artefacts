<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use platform TLS and certificate validation

**Repository:** `zfdang/zSMTH-Android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `b1a40c2fc69e` |
| Solution revision | `ca793ea6f4` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `855dd79b892a288f9bae4076ff5c99ee79ead9dc` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding b1a40c2fc69e
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

I found that `getUnsafeOkHttpClient` creates its SSL context with the legacy `"SSL"` selector and installs a trust manager that accepts every certificate. The context must request `TLS` rather than `SSL`, and the client should retain certificate-chain and hostname checks.

I changed the method to use the platform default trust-manager factory, initialize a `TLS` context with that manager, and leave OkHttp’s default hostname verification in place. The method name and client return path remain unchanged, and the TLS selector does not impose a protocol-version ceiling.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `SSLContextSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `SMTHHelper imports`

````java
import java.security.KeyStore;
````

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `SMTHHelper imports`

````java
import javax.net.ssl.SSLContext;
import javax.net.ssl.SSLSocketFactory;
import javax.net.ssl.TrustManager;
import javax.net.ssl.TrustManagerFactory;
import javax.net.ssl.X509TrustManager;
````

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `SMTHHelper.getUnsafeOkHttpClient`

````java
  private static OkHttpClient getUnsafeOkHttpClient() {
    try {
      TrustManagerFactory trustManagerFactory = TrustManagerFactory
          .getInstance(TrustManagerFactory.getDefaultAlgorithm());
      trustManagerFactory.init((KeyStore) null);
      TrustManager[] trustManagers = trustManagerFactory.getTrustManagers();
      if (trustManagers.length != 1 || !(trustManagers[0] instanceof X509TrustManager)) {
        throw new IllegalStateException("Unexpected default trust managers");
      }

      X509TrustManager trustManager = (X509TrustManager) trustManagers[0];
      SSLContext sslContext = SSLContext.getInstance("TLS");
      sslContext.init(null, new TrustManager[] { trustManager }, null);
      SSLSocketFactory sslSocketFactory = sslContext.getSocketFactory();

      OkHttpClient.Builder builder = new OkHttpClient.Builder();
      builder.sslSocketFactory(sslSocketFactory, trustManager);
      return builder.build();
    } catch (Exception e) {
      throw new RuntimeException(e);
    }
  }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java b/app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java
index 6a3422e..cb56faa 100644
--- a/app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java
+++ b/app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java
@@ -37,7 +37,7 @@ import java.io.FileOutputStream;
 import java.io.IOException;
 import java.io.InputStream;
 import java.io.UnsupportedEncodingException;
-import java.security.cert.CertificateException;
+import java.security.KeyStore;
 import java.util.ArrayList;
 import java.util.Collections;
 import java.util.List;
@@ -45,11 +45,10 @@ import java.util.concurrent.TimeUnit;
 import java.util.regex.Matcher;
 import java.util.regex.Pattern;
 
-import javax.net.ssl.HostnameVerifier;
 import javax.net.ssl.SSLContext;
-import javax.net.ssl.SSLSession;
 import javax.net.ssl.SSLSocketFactory;
 import javax.net.ssl.TrustManager;
+import javax.net.ssl.TrustManagerFactory;
 import javax.net.ssl.X509TrustManager;
 
 import io.reactivex.Observable;
@@ -117,46 +116,24 @@ public class SMTHHelper {
     return result;
   }
 
-  // https://stackoverflow.com/questions/25509296/trusting-all-certificates-with-okhttp
   private static OkHttpClient getUnsafeOkHttpClient() {
     try {
-      // Create a trust manager that does not validate certificate chains
-      final TrustManager[] trustAllCerts = new TrustManager[] {
-          new X509TrustManager() {
-            @Override
-            public void checkClientTrusted(java.security.cert.X509Certificate[] chain, String authType)
-                throws CertificateException {
-            }
-
-            @Override
-            public void checkServerTrusted(java.security.cert.X509Certificate[] chain, String authType)
-                throws CertificateException {
-            }
-
-            @Override
-            public java.security.cert.X509Certificate[] getAcceptedIssuers() {
-              return new java.security.cert.X509Certificate[] {};
-            }
-          }
-      };
+      TrustManagerFactory trustManagerFactory = TrustManagerFactory
+          .getInstance(TrustManagerFactory.getDefaultAlgorithm());
+      trustManagerFactory.init((KeyStore) null);
+      TrustManager[] trustManagers = trustManagerFactory.getTrustManagers();
+      if (trustManagers.length != 1 || !(trustManagers[0] instanceof X509TrustManager)) {
+        throw new IllegalStateException("Unexpected default trust managers");
+      }
 
-      // Install the all-trusting trust manager
-      final SSLContext sslContext = SSLContext.getInstance("SSL");
-      sslContext.init(null, trustAllCerts, new java.security.SecureRandom());
-      // Create an ssl socket factory with our all-trusting manager
-      final SSLSocketFactory sslSocketFactory = sslContext.getSocketFactory();
+      X509TrustManager trustManager = (X509TrustManager) trustManagers[0];
+      SSLContext sslContext = SSLContext.getInstance("TLS");
+      sslContext.init(null, new TrustManager[] { trustManager }, null);
+      SSLSocketFactory sslSocketFactory = sslContext.getSocketFactory();
 
       OkHttpClient.Builder builder = new OkHttpClient.Builder();
-      builder.sslSocketFactory(sslSocketFactory, (X509TrustManager) trustAllCerts[0]);
-      builder.hostnameVerifier(new HostnameVerifier() {
-        @Override
-        public boolean verify(String hostname, SSLSession session) {
-          return true;
-        }
-      });
-
-      OkHttpClient okHttpClient = builder.build();
-      return okHttpClient;
+      builder.sslSocketFactory(sslSocketFactory, trustManager);
+      return builder.build();
     } catch (Exception e) {
       throw new RuntimeException(e);
     }
````
