<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use TLS and validate certificates in the OkHttp client

**Repository:** `zfdang/zSMTH-Android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `b1a40c2fc69e` |
| Solution revision | `c5d8e33145` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `9d7a529b6bf16844626a35ad258cbb799fcdea97` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding b1a40c2fc69e
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `SMTHHelper.getUnsafeOkHttpClient` in `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java`.

The OkHttp client currently uses the `SSL` SSLContext selector, trusts every certificate chain, and accepts every hostname. The selector violates the API requirement that allows only `TLSv1.2` or `TLSv1.3`.

I replaced the trust-all setup with a composite trust manager that accepts chains trusted by either the platform trust store or the bundled ISRG Root X1 certificate, and rejects chains rejected by both. I also removed the unconditional hostname verifier so OkHttp retains its default hostname checks, and configured the SSL context with a negotiating TLS selector. This is safe because the client now supplies the same composite manager to both the SSL context and OkHttp.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `SSLContextSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `TLS trust imports`

````java
import java.security.KeyStore;
import java.security.cert.CertificateException;
import java.security.cert.CertificateFactory;
import java.security.cert.X509Certificate;
````

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `Hostname verifier imports`

````java
import javax.net.ssl.SSLContext;
````

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `Trust manager imports`

````java
import javax.net.ssl.TrustManager;
import javax.net.ssl.TrustManagerFactory;
import javax.net.ssl.X509TrustManager;
````

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `getUnsafeOkHttpClient`

````java
  private static OkHttpClient getUnsafeOkHttpClient() {
    try {
      TrustManagerFactory platformTrustManagerFactory =
          TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm());
      platformTrustManagerFactory.init((KeyStore) null);
      X509TrustManager platformTrustManagerCandidate = null;
      for (TrustManager trustManager : platformTrustManagerFactory.getTrustManagers()) {
        if (trustManager instanceof X509TrustManager) {
          platformTrustManagerCandidate = (X509TrustManager) trustManager;
          break;
        }
      }
      if (platformTrustManagerCandidate == null) {
        throw new CertificateException("No platform X509TrustManager is available");
      }
      final X509TrustManager platformTrustManager = platformTrustManagerCandidate;

      KeyStore bundledKeyStore = KeyStore.getInstance(KeyStore.getDefaultType());
      bundledKeyStore.load(null, null);
      InputStream certificateInputStream = SMTHApplication.getAppContext().getResources()
          .openRawResource(com.zfdang.zsmth_android.R.raw.tls_root_isrg_root_x1);
      try {
        CertificateFactory certificateFactory = CertificateFactory.getInstance("X.509");
        X509Certificate bundledCertificate = (X509Certificate) certificateFactory
            .generateCertificate(certificateInputStream);
        bundledKeyStore.setCertificateEntry("isrg_root_x1", bundledCertificate);
      } finally {
        certificateInputStream.close();
      }

      TrustManagerFactory bundledTrustManagerFactory =
          TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm());
      bundledTrustManagerFactory.init(bundledKeyStore);
      X509TrustManager bundledTrustManagerCandidate = null;
      for (TrustManager trustManager : bundledTrustManagerFactory.getTrustManagers()) {
        if (trustManager instanceof X509TrustManager) {
          bundledTrustManagerCandidate = (X509TrustManager) trustManager;
          break;
        }
      }
      if (bundledTrustManagerCandidate == null) {
        throw new CertificateException("No bundled X509TrustManager is available");
      }
      final X509TrustManager bundledTrustManager = bundledTrustManagerCandidate;

      X509TrustManager compositeTrustManager = new X509TrustManager() {
        @Override
        public void checkClientTrusted(X509Certificate[] chain, String authType) throws CertificateException {
          try {
            platformTrustManager.checkClientTrusted(chain, authType);
          } catch (CertificateException platformException) {
            bundledTrustManager.checkClientTrusted(chain, authType);
          }
        }

        @Override
        public void checkServerTrusted(X509Certificate[] chain, String authType) throws CertificateException {
          try {
            platformTrustManager.checkServerTrusted(chain, authType);
          } catch (CertificateException platformException) {
            bundledTrustManager.checkServerTrusted(chain, authType);
          }
        }

        @Override
        public X509Certificate[] getAcceptedIssuers() {
          X509Certificate[] platformIssuers = platformTrustManager.getAcceptedIssuers();
          X509Certificate[] bundledIssuers = bundledTrustManager.getAcceptedIssuers();
          X509Certificate[] acceptedIssuers = new X509Certificate[platformIssuers.length + bundledIssuers.length];
          System.arraycopy(platformIssuers, 0, acceptedIssuers, 0, platformIssuers.length);
          System.arraycopy(bundledIssuers, 0, acceptedIssuers, platformIssuers.length, bundledIssuers.length);
          return acceptedIssuers;
        }
      };

      SSLContext sslContext = SSLContext.getInstance("TLS");
      sslContext.init(null, new TrustManager[] { compositeTrustManager }, new java.security.SecureRandom());
      SSLSocketFactory sslSocketFactory = sslContext.getSocketFactory();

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
index 6a3422e..d539af1 100644
--- a/app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java
+++ b/app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java
@@ -37,7 +37,10 @@ import java.io.FileOutputStream;
 import java.io.IOException;
 import java.io.InputStream;
 import java.io.UnsupportedEncodingException;
+import java.security.KeyStore;
 import java.security.cert.CertificateException;
+import java.security.cert.CertificateFactory;
+import java.security.cert.X509Certificate;
 import java.util.ArrayList;
 import java.util.Collections;
 import java.util.List;
@@ -45,11 +48,10 @@ import java.util.concurrent.TimeUnit;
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
@@ -117,46 +119,88 @@ public class SMTHHelper {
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
+      TrustManagerFactory platformTrustManagerFactory =
+          TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm());
+      platformTrustManagerFactory.init((KeyStore) null);
+      X509TrustManager platformTrustManagerCandidate = null;
+      for (TrustManager trustManager : platformTrustManagerFactory.getTrustManagers()) {
+        if (trustManager instanceof X509TrustManager) {
+          platformTrustManagerCandidate = (X509TrustManager) trustManager;
+          break;
+        }
+      }
+      if (platformTrustManagerCandidate == null) {
+        throw new CertificateException("No platform X509TrustManager is available");
+      }
+      final X509TrustManager platformTrustManager = platformTrustManagerCandidate;
+
+      KeyStore bundledKeyStore = KeyStore.getInstance(KeyStore.getDefaultType());
+      bundledKeyStore.load(null, null);
+      InputStream certificateInputStream = SMTHApplication.getAppContext().getResources()
+          .openRawResource(com.zfdang.zsmth_android.R.raw.tls_root_isrg_root_x1);
+      try {
+        CertificateFactory certificateFactory = CertificateFactory.getInstance("X.509");
+        X509Certificate bundledCertificate = (X509Certificate) certificateFactory
+            .generateCertificate(certificateInputStream);
+        bundledKeyStore.setCertificateEntry("isrg_root_x1", bundledCertificate);
+      } finally {
+        certificateInputStream.close();
+      }
 
-            @Override
-            public void checkServerTrusted(java.security.cert.X509Certificate[] chain, String authType)
-                throws CertificateException {
-            }
+      TrustManagerFactory bundledTrustManagerFactory =
+          TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm());
+      bundledTrustManagerFactory.init(bundledKeyStore);
+      X509TrustManager bundledTrustManagerCandidate = null;
+      for (TrustManager trustManager : bundledTrustManagerFactory.getTrustManagers()) {
+        if (trustManager instanceof X509TrustManager) {
+          bundledTrustManagerCandidate = (X509TrustManager) trustManager;
+          break;
+        }
+      }
+      if (bundledTrustManagerCandidate == null) {
+        throw new CertificateException("No bundled X509TrustManager is available");
+      }
+      final X509TrustManager bundledTrustManager = bundledTrustManagerCandidate;
 
-            @Override
-            public java.security.cert.X509Certificate[] getAcceptedIssuers() {
-              return new java.security.cert.X509Certificate[] {};
-            }
+      X509TrustManager compositeTrustManager = new X509TrustManager() {
+        @Override
+        public void checkClientTrusted(X509Certificate[] chain, String authType) throws CertificateException {
+          try {
+            platformTrustManager.checkClientTrusted(chain, authType);
+          } catch (CertificateException platformException) {
+            bundledTrustManager.checkClientTrusted(chain, authType);
           }
-      };
+        }
 
-      // Install the all-trusting trust manager
-      final SSLContext sslContext = SSLContext.getInstance("SSL");
-      sslContext.init(null, trustAllCerts, new java.security.SecureRandom());
-      // Create an ssl socket factory with our all-trusting manager
-      final SSLSocketFactory sslSocketFactory = sslContext.getSocketFactory();
+        @Override
+        public void checkServerTrusted(X509Certificate[] chain, String authType) throws CertificateException {
+          try {
+            platformTrustManager.checkServerTrusted(chain, authType);
+          } catch (CertificateException platformException) {
+            bundledTrustManager.checkServerTrusted(chain, authType);
+          }
+        }
 
-      OkHttpClient.Builder builder = new OkHttpClient.Builder();
-      builder.sslSocketFactory(sslSocketFactory, (X509TrustManager) trustAllCerts[0]);
-      builder.hostnameVerifier(new HostnameVerifier() {
         @Override
-        public boolean verify(String hostname, SSLSession session) {
-          return true;
+        public X509Certificate[] getAcceptedIssuers() {
+          X509Certificate[] platformIssuers = platformTrustManager.getAcceptedIssuers();
+          X509Certificate[] bundledIssuers = bundledTrustManager.getAcceptedIssuers();
+          X509Certificate[] acceptedIssuers = new X509Certificate[platformIssuers.length + bundledIssuers.length];
+          System.arraycopy(platformIssuers, 0, acceptedIssuers, 0, platformIssuers.length);
+          System.arraycopy(bundledIssuers, 0, acceptedIssuers, platformIssuers.length, bundledIssuers.length);
+          return acceptedIssuers;
         }
-      });
+      };
 
-      OkHttpClient okHttpClient = builder.build();
-      return okHttpClient;
+      SSLContext sslContext = SSLContext.getInstance("TLS");
+      sslContext.init(null, new TrustManager[] { compositeTrustManager }, new java.security.SecureRandom());
+      SSLSocketFactory sslSocketFactory = sslContext.getSocketFactory();
+
+      OkHttpClient.Builder builder = new OkHttpClient.Builder();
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
