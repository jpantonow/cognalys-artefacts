<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use TLS and validate certificates in the OkHttp client

**Repository:** `zfdang/zSMTH-Android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `b1a40c2fc69e` |
| Solution revision | `e6166aea04` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `58bfb72ef23e8ffdabcb9d9b86ff17a3f0e91b85` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding b1a40c2fc69e
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Today, `getUnsafeOkHttpClient` creates its SSL context with `"SSL"`, accepts every certificate chain, and uses a permissive hostname verifier. The SSL context selector does not meet the required TLS selector values: `TLSV1.2`, `TLSV1.3`, or `TLS`.

I changed the context to use `TLS` and replaced the trust-all setup with a composite trust manager backed by the platform store and the bundled ISRG Root X1 certificate. OkHttp now receives that same manager and socket factory while retaining its default hostname verification. This is safe because chains rejected by both trust stores remain rejected.

I checked the certificate chains of `m.newsmth.net` and `www.newsmth.net`: both lead to ISRG Root X1. Android only includes that root from 7.1.1 and the app supports API 21, so it is bundled with the app (valid until 2035) and trusted alongside the system store. `static.newsmth.net` does not resolve from my network, so I could not check its chain; if it does not lead to a root the system store or the bundled certificate trusts, those connections will fail. OkHttp 4.12.0 already negotiates only TLS 1.2 and 1.3 by default (TLS 1.0 and 1.1 were dropped in OkHttp 3.13), so no protocol filter was added; newer TLS versions arrive with OkHttp updates.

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
import com.zfdang.zsmth_android.R;
import com.zfdang.zsmth_android.Settings;
````

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `SMTHHelper TLS imports`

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
      TrustManagerFactory platformTrustManagerFactory = TrustManagerFactory
          .getInstance(TrustManagerFactory.getDefaultAlgorithm());
      platformTrustManagerFactory.init((java.security.KeyStore) null);
      X509TrustManager platformTrustManager = null;
      for (TrustManager trustManager : platformTrustManagerFactory.getTrustManagers()) {
        if (trustManager instanceof X509TrustManager) {
          platformTrustManager = (X509TrustManager) trustManager;
          break;
        }
      }
      if (platformTrustManager == null) {
        throw new IllegalStateException("Platform trust manager is not an X509TrustManager");
      }

      java.security.KeyStore bundledKeyStore = java.security.KeyStore
          .getInstance(java.security.KeyStore.getDefaultType());
      bundledKeyStore.load(null, null);
      InputStream certificateInput = SMTHApplication.getAppContext().getResources()
          .openRawResource(R.raw.tls_root_isrg_root_x1);
      try {
        java.security.cert.CertificateFactory certificateFactory = java.security.cert.CertificateFactory
            .getInstance("X.509");
        bundledKeyStore.setCertificateEntry("isrg-root-x1", certificateFactory.generateCertificate(certificateInput));
      } finally {
        certificateInput.close();
      }

      TrustManagerFactory bundledTrustManagerFactory = TrustManagerFactory
          .getInstance(TrustManagerFactory.getDefaultAlgorithm());
      bundledTrustManagerFactory.init(bundledKeyStore);
      X509TrustManager bundledTrustManager = null;
      for (TrustManager trustManager : bundledTrustManagerFactory.getTrustManagers()) {
        if (trustManager instanceof X509TrustManager) {
          bundledTrustManager = (X509TrustManager) trustManager;
          break;
        }
      }
      if (bundledTrustManager == null) {
        throw new IllegalStateException("Bundled trust manager is not an X509TrustManager");
      }

      final X509TrustManager platformDelegate = platformTrustManager;
      final X509TrustManager bundledDelegate = bundledTrustManager;
      final X509TrustManager compositeTrustManager = new X509TrustManager() {
        @Override
        public void checkClientTrusted(java.security.cert.X509Certificate[] chain, String authType)
            throws CertificateException {
          try {
            platformDelegate.checkClientTrusted(chain, authType);
          } catch (CertificateException platformFailure) {
            try {
              bundledDelegate.checkClientTrusted(chain, authType);
            } catch (CertificateException bundledFailure) {
              bundledFailure.addSuppressed(platformFailure);
              throw bundledFailure;
            }
          }
        }

        @Override
        public void checkServerTrusted(java.security.cert.X509Certificate[] chain, String authType)
            throws CertificateException {
          try {
            platformDelegate.checkServerTrusted(chain, authType);
          } catch (CertificateException platformFailure) {
            try {
              bundledDelegate.checkServerTrusted(chain, authType);
            } catch (CertificateException bundledFailure) {
              bundledFailure.addSuppressed(platformFailure);
              throw bundledFailure;
            }
          }
        }

        @Override
        public java.security.cert.X509Certificate[] getAcceptedIssuers() {
          List<java.security.cert.X509Certificate> acceptedIssuers = new ArrayList<>();
          Collections.addAll(acceptedIssuers, platformDelegate.getAcceptedIssuers());
          Collections.addAll(acceptedIssuers, bundledDelegate.getAcceptedIssuers());
          return acceptedIssuers.toArray(new java.security.cert.X509Certificate[acceptedIssuers.size()]);
        }
      };

      final SSLContext sslContext = SSLContext.getInstance("TLS");
      sslContext.init(null, new TrustManager[] { compositeTrustManager }, new java.security.SecureRandom());
      final SSLSocketFactory sslSocketFactory = sslContext.getSocketFactory();

      OkHttpClient.Builder builder = new OkHttpClient.Builder();
      builder.sslSocketFactory(sslSocketFactory, compositeTrustManager);
      return builder.build();
    } catch (Exception e) {
      throw new RuntimeException(e);
    }
  }
````

#### `app/src/main/res/raw/tls_root_isrg_root_x1.pem` — `tls_root_isrg_root_x1.pem`

````text
-----BEGIN CERTIFICATE-----
MIIFazCCA1OgAwIBAgIRAIIQz7DSQONZRGPgu2OCiwAwDQYJKoZIhvcNAQELBQAw
TzELMAkGA1UEBhMCVVMxKTAnBgNVBAoTIEludGVybmV0IFNlY3VyaXR5IFJlc2Vh
cmNoIEdyb3VwMRUwEwYDVQQDEwxJU1JHIFJvb3QgWDEwHhcNMTUwNjA0MTEwNDM4
WhcNMzUwNjA0MTEwNDM4WjBPMQswCQYDVQQGEwJVUzEpMCcGA1UEChMgSW50ZXJu
ZXQgU2VjdXJpdHkgUmVzZWFyY2ggR3JvdXAxFTATBgNVBAMTDElTUkcgUm9vdCBY
MTCCAiIwDQYJKoZIhvcNAQEBBQADggIPADCCAgoCggIBAK3oJHP0FDfzm54rVygc
h77ct984kIxuPOZXoHj3dcKi/vVqbvYATyjb3miGbESTtrFj/RQSa78f0uoxmyF+
0TM8ukj13Xnfs7j/EvEhmkvBioZxaUpmZmyPfjxwv60pIgbz5MDmgK7iS4+3mX6U
A5/TR5d8mUgjU+g4rk8Kb4Mu0UlXjIB0ttov0DiNewNwIRt18jA8+o+u3dpjq+sW
T8KOEUt+zwvo/7V3LvSye0rgTBIlDHCNAymg4VMk7BPZ7hm/ELNKjD+Jo2FR3qyH
B5T0Y3HsLuJvW5iB4YlcNHlsdu87kGJ55tukmi8mxdAQ4Q7e2RCOFvu396j3x+UC
B5iPNgiV5+I3lg02dZ77DnKxHZu8A/lJBdiB3QW0KtZB6awBdpUKD9jf1b0SHzUv
KBds0pjBqAlkd25HN7rOrFleaJ1/ctaJxQZBKT5ZPt0m9STJEadao0xAH0ahmbWn
OlFuhjuefXKnEgV4We0+UXgVCwOPjdAvBbI+e0ocS3MFEvzG6uBQE3xDk3SzynTn
jh8BCNAw1FtxNrQHusEwMFxIt4I7mKZ9YIqioymCzLq9gwQbooMDQaHWBfEbwrbw
qHyGO0aoSCqI3Haadr8faqU9GY/rOPNk3sgrDQoo//fb4hVC1CLQJ13hef4Y53CI
rU7m2Ys6xt0nUW7/vGT1M0NPAgMBAAGjQjBAMA4GA1UdDwEB/wQEAwIBBjAPBgNV
HRMBAf8EBTADAQH/MB0GA1UdDgQWBBR5tFnme7bl5AFzgAiIyBpY9umbbjANBgkq
hkiG9w0BAQsFAAOCAgEAVR9YqbyyqFDQDLHYGmkgJykIrGF1XIpu+ILlaS/V9lZL
ubhzEFnTIZd+50xx+7LSYK05qAvqFyFWhfFQDlnrzuBZ6brJFe+GnY+EgPbk6ZGQ
3BebYhtF8GaV0nxvwuo77x/Py9auJ/GpsMiu/X1+mvoiBOv/2X/qkSsisRcOj/KK
NFtY2PwByVS5uCbMiogziUwthDyC3+6WVwW6LLv3xLfHTjuCvjHIInNzktHCgKQ5
ORAzI4JMPJ+GslWYHb4phowim57iaztXOoJwTdwJx4nLCgdNbOhdjsnvzqvHu7Ur
TkXWStAmzOVyyghqpZXjFaH3pO3JLF+l+/+sKAIuvtd7u+Nxe5AW0wdeRlN8NwdC
jNPElpzVmbUq4JUagEiuTDkHzsxHpFKVK7q4+63SM1N95R1NbdWhscdCb+ZAJzVc
oyi3B43njTOQ5yOf+1CceWxG1bQVs5ZufpsMljq4Ui0/1lvh+wjChP4kqKOJ2qxq
4RgqsahDYVvTH9w7jXbyLeiNdd8XM2w9U/t7y0Ff/9yi0GE44Za4rF2LN9d11TPA
mRGunUHBcnWEvgJBQl9nJEiU0Zsnvgc/ubhPgXRR4Xq37Z0j4r7g1SgEEzwxA57d
emyPxgcYxn/eR44/KJ4EBs+lVDR3veyJm+kXQ99b21/+jh5Xos1AnX5iItreGCc=
-----END CERTIFICATE-----
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java b/app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java
index 6a3422e..a6c1dd3 100644
--- a/app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java
+++ b/app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java
@@ -14,6 +14,7 @@ import com.esotericsoftware.kryo.Kryo;
 import com.esotericsoftware.kryo.io.Input;
 import com.esotericsoftware.kryo.io.Output;
 import com.zfdang.SMTHApplication;
+import com.zfdang.zsmth_android.R;
 import com.zfdang.zsmth_android.Settings;
 import com.zfdang.zsmth_android.WebviewCookieHandler;
 import com.zfdang.zsmth_android.helpers.MakeList;
@@ -45,11 +46,10 @@ import java.util.concurrent.TimeUnit;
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
@@ -117,46 +117,98 @@ public class SMTHHelper {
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
+      TrustManagerFactory platformTrustManagerFactory = TrustManagerFactory
+          .getInstance(TrustManagerFactory.getDefaultAlgorithm());
+      platformTrustManagerFactory.init((java.security.KeyStore) null);
+      X509TrustManager platformTrustManager = null;
+      for (TrustManager trustManager : platformTrustManagerFactory.getTrustManagers()) {
+        if (trustManager instanceof X509TrustManager) {
+          platformTrustManager = (X509TrustManager) trustManager;
+          break;
+        }
+      }
+      if (platformTrustManager == null) {
+        throw new IllegalStateException("Platform trust manager is not an X509TrustManager");
+      }
 
-            @Override
-            public void checkServerTrusted(java.security.cert.X509Certificate[] chain, String authType)
-                throws CertificateException {
+      java.security.KeyStore bundledKeyStore = java.security.KeyStore
+          .getInstance(java.security.KeyStore.getDefaultType());
+      bundledKeyStore.load(null, null);
+      InputStream certificateInput = SMTHApplication.getAppContext().getResources()
+          .openRawResource(R.raw.tls_root_isrg_root_x1);
+      try {
+        java.security.cert.CertificateFactory certificateFactory = java.security.cert.CertificateFactory
+            .getInstance("X.509");
+        bundledKeyStore.setCertificateEntry("isrg-root-x1", certificateFactory.generateCertificate(certificateInput));
+      } finally {
+        certificateInput.close();
+      }
+
+      TrustManagerFactory bundledTrustManagerFactory = TrustManagerFactory
+          .getInstance(TrustManagerFactory.getDefaultAlgorithm());
+      bundledTrustManagerFactory.init(bundledKeyStore);
+      X509TrustManager bundledTrustManager = null;
+      for (TrustManager trustManager : bundledTrustManagerFactory.getTrustManagers()) {
+        if (trustManager instanceof X509TrustManager) {
+          bundledTrustManager = (X509TrustManager) trustManager;
+          break;
+        }
+      }
+      if (bundledTrustManager == null) {
+        throw new IllegalStateException("Bundled trust manager is not an X509TrustManager");
+      }
+
+      final X509TrustManager platformDelegate = platformTrustManager;
+      final X509TrustManager bundledDelegate = bundledTrustManager;
+      final X509TrustManager compositeTrustManager = new X509TrustManager() {
+        @Override
+        public void checkClientTrusted(java.security.cert.X509Certificate[] chain, String authType)
+            throws CertificateException {
+          try {
+            platformDelegate.checkClientTrusted(chain, authType);
+          } catch (CertificateException platformFailure) {
+            try {
+              bundledDelegate.checkClientTrusted(chain, authType);
+            } catch (CertificateException bundledFailure) {
+              bundledFailure.addSuppressed(platformFailure);
+              throw bundledFailure;
             }
+          }
+        }
 
-            @Override
-            public java.security.cert.X509Certificate[] getAcceptedIssuers() {
-              return new java.security.cert.X509Certificate[] {};
+        @Override
+        public void checkServerTrusted(java.security.cert.X509Certificate[] chain, String authType)
+            throws CertificateException {
+          try {
+            platformDelegate.checkServerTrusted(chain, authType);
+          } catch (CertificateException platformFailure) {
+            try {
+              bundledDelegate.checkServerTrusted(chain, authType);
+            } catch (CertificateException bundledFailure) {
+              bundledFailure.addSuppressed(platformFailure);
+              throw bundledFailure;
             }
           }
+        }
+
+        @Override
+        public java.security.cert.X509Certificate[] getAcceptedIssuers() {
+          List<java.security.cert.X509Certificate> acceptedIssuers = new ArrayList<>();
+          Collections.addAll(acceptedIssuers, platformDelegate.getAcceptedIssuers());
+          Collections.addAll(acceptedIssuers, bundledDelegate.getAcceptedIssuers());
+          return acceptedIssuers.toArray(new java.security.cert.X509Certificate[acceptedIssuers.size()]);
+        }
       };
 
-      // Install the all-trusting trust manager
-      final SSLContext sslContext = SSLContext.getInstance("SSL");
-      sslContext.init(null, trustAllCerts, new java.security.SecureRandom());
-      // Create an ssl socket factory with our all-trusting manager
+      final SSLContext sslContext = SSLContext.getInstance("TLS");
+      sslContext.init(null, new TrustManager[] { compositeTrustManager }, new java.security.SecureRandom());
       final SSLSocketFactory sslSocketFactory = sslContext.getSocketFactory();
 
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
+      builder.sslSocketFactory(sslSocketFactory, compositeTrustManager);
+      return builder.build();
     } catch (Exception e) {
       throw new RuntimeException(e);
     }
diff --git a/app/src/main/res/raw/tls_root_isrg_root_x1.pem b/app/src/main/res/raw/tls_root_isrg_root_x1.pem
new file mode 100644
index 0000000..b85c803
--- /dev/null
+++ b/app/src/main/res/raw/tls_root_isrg_root_x1.pem
@@ -0,0 +1,31 @@
+-----BEGIN CERTIFICATE-----
+MIIFazCCA1OgAwIBAgIRAIIQz7DSQONZRGPgu2OCiwAwDQYJKoZIhvcNAQELBQAw
+TzELMAkGA1UEBhMCVVMxKTAnBgNVBAoTIEludGVybmV0IFNlY3VyaXR5IFJlc2Vh
+cmNoIEdyb3VwMRUwEwYDVQQDEwxJU1JHIFJvb3QgWDEwHhcNMTUwNjA0MTEwNDM4
+WhcNMzUwNjA0MTEwNDM4WjBPMQswCQYDVQQGEwJVUzEpMCcGA1UEChMgSW50ZXJu
+ZXQgU2VjdXJpdHkgUmVzZWFyY2ggR3JvdXAxFTATBgNVBAMTDElTUkcgUm9vdCBY
+MTCCAiIwDQYJKoZIhvcNAQEBBQADggIPADCCAgoCggIBAK3oJHP0FDfzm54rVygc
+h77ct984kIxuPOZXoHj3dcKi/vVqbvYATyjb3miGbESTtrFj/RQSa78f0uoxmyF+
+0TM8ukj13Xnfs7j/EvEhmkvBioZxaUpmZmyPfjxwv60pIgbz5MDmgK7iS4+3mX6U
+A5/TR5d8mUgjU+g4rk8Kb4Mu0UlXjIB0ttov0DiNewNwIRt18jA8+o+u3dpjq+sW
+T8KOEUt+zwvo/7V3LvSye0rgTBIlDHCNAymg4VMk7BPZ7hm/ELNKjD+Jo2FR3qyH
+B5T0Y3HsLuJvW5iB4YlcNHlsdu87kGJ55tukmi8mxdAQ4Q7e2RCOFvu396j3x+UC
+B5iPNgiV5+I3lg02dZ77DnKxHZu8A/lJBdiB3QW0KtZB6awBdpUKD9jf1b0SHzUv
+KBds0pjBqAlkd25HN7rOrFleaJ1/ctaJxQZBKT5ZPt0m9STJEadao0xAH0ahmbWn
+OlFuhjuefXKnEgV4We0+UXgVCwOPjdAvBbI+e0ocS3MFEvzG6uBQE3xDk3SzynTn
+jh8BCNAw1FtxNrQHusEwMFxIt4I7mKZ9YIqioymCzLq9gwQbooMDQaHWBfEbwrbw
+qHyGO0aoSCqI3Haadr8faqU9GY/rOPNk3sgrDQoo//fb4hVC1CLQJ13hef4Y53CI
+rU7m2Ys6xt0nUW7/vGT1M0NPAgMBAAGjQjBAMA4GA1UdDwEB/wQEAwIBBjAPBgNV
+HRMBAf8EBTADAQH/MB0GA1UdDgQWBBR5tFnme7bl5AFzgAiIyBpY9umbbjANBgkq
+hkiG9w0BAQsFAAOCAgEAVR9YqbyyqFDQDLHYGmkgJykIrGF1XIpu+ILlaS/V9lZL
+ubhzEFnTIZd+50xx+7LSYK05qAvqFyFWhfFQDlnrzuBZ6brJFe+GnY+EgPbk6ZGQ
+3BebYhtF8GaV0nxvwuo77x/Py9auJ/GpsMiu/X1+mvoiBOv/2X/qkSsisRcOj/KK
+NFtY2PwByVS5uCbMiogziUwthDyC3+6WVwW6LLv3xLfHTjuCvjHIInNzktHCgKQ5
+ORAzI4JMPJ+GslWYHb4phowim57iaztXOoJwTdwJx4nLCgdNbOhdjsnvzqvHu7Ur
+TkXWStAmzOVyyghqpZXjFaH3pO3JLF+l+/+sKAIuvtd7u+Nxe5AW0wdeRlN8NwdC
+jNPElpzVmbUq4JUagEiuTDkHzsxHpFKVK7q4+63SM1N95R1NbdWhscdCb+ZAJzVc
+oyi3B43njTOQ5yOf+1CceWxG1bQVs5ZufpsMljq4Ui0/1lvh+wjChP4kqKOJ2qxq
+4RgqsahDYVvTH9w7jXbyLeiNdd8XM2w9U/t7y0Ff/9yi0GE44Za4rF2LN9d11TPA
+mRGunUHBcnWEvgJBQl9nJEiU0Zsnvgc/ubhPgXRR4Xq37Z0j4r7g1SgEEzwxA57d
+emyPxgcYxn/eR44/KJ4EBs+lVDR3veyJm+kXQ99b21/+jh5Xos1AnX5iItreGCc=
+-----END CERTIFICATE-----
````
