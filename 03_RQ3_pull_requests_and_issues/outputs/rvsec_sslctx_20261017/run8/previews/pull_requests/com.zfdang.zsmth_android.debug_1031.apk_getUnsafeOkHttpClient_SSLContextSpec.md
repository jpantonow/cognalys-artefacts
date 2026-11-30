<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use TLS and restore HTTPS certificate validation

**Repository:** `zfdang/zSMTH-Android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `b1a40c2fc69e` |
| Solution revision | `472cd051b9` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `536b98a90d0cd97fbe328f6c1aa55b2d26d1a673` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding b1a40c2fc69e
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `SMTHHelper.getUnsafeOkHttpClient` in `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java`.

I found the HTTPS client creating its SSL context with `SSL`, accepting every certificate chain, and bypassing hostname checks. `SSL` is not an allowed protocol value; the allowed values are `TLSV1.2`, `TLSV1.3`, and `TLS`.

I switched the context to `TLS` and replaced the accept-all manager with platform trust plus a bundled ISRG Root X1 fallback. I also removed the custom hostname bypass so OkHttp performs its normal hostname validation. This preserves standard platform trust while supporting the bundled root when needed.

I checked `m.newsmth.net` and `www.newsmth.net`: both chain to ISRG Root X1, which Android trusts only from 7.1.1 (the app supports API 21), so the root is bundled (valid until 2035). `static.newsmth.net` does not resolve from my network, so its chain is unchecked. OkHttp 4.12.0 already negotiates only TLS 1.2 and 1.3 by default, so no protocol filter was added.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `SSLContextSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `R import`

````java
import com.zfdang.zsmth_android.R;
import com.zfdang.zsmth_android.Settings;
````

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `TLS trust imports`

````java
import java.io.UnsupportedEncodingException;
import java.security.KeyStore;
import java.security.SecureRandom;
import java.security.cert.CertificateException;
import java.security.cert.CertificateFactory;
import java.security.cert.X509Certificate;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.concurrent.TimeUnit;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import javax.net.ssl.SSLContext;
import javax.net.ssl.SSLSocketFactory;
import javax.net.ssl.TrustManager;
import javax.net.ssl.TrustManagerFactory;
import javax.net.ssl.X509TrustManager;
````

#### `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java` — `getUnsafeOkHttpClient`

````java
  // Builds the HTTPS client with platform trust and the bundled legacy-device root fallback.
  private static OkHttpClient getUnsafeOkHttpClient() {
    try {
      TrustManagerFactory platformTrustManagerFactory = TrustManagerFactory
          .getInstance(TrustManagerFactory.getDefaultAlgorithm());
      platformTrustManagerFactory.init((KeyStore) null);
      X509TrustManager platformTrustManager = null;
      for (TrustManager trustManager : platformTrustManagerFactory.getTrustManagers()) {
        if (trustManager instanceof X509TrustManager) {
          platformTrustManager = (X509TrustManager) trustManager;
          break;
        }
      }
      if (platformTrustManager == null) {
        throw new CertificateException("No platform X509TrustManager available");
      }

      CertificateFactory certificateFactory = CertificateFactory.getInstance("X.509");
      X509Certificate rootCertificate;
      try (InputStream certificateInput = SMTHApplication.getAppContext().getResources()
          .openRawResource(R.raw.tls_root_isrg_root_x1)) {
        rootCertificate = (X509Certificate) certificateFactory.generateCertificate(certificateInput);
      }

      KeyStore bundledKeyStore = KeyStore.getInstance(KeyStore.getDefaultType());
      bundledKeyStore.load(null, null);
      bundledKeyStore.setCertificateEntry("isrg-root-x1", rootCertificate);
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
        throw new CertificateException("No bundled-root X509TrustManager available");
      }

      final X509TrustManager defaultTrustManager = platformTrustManager;
      final X509TrustManager fallbackTrustManager = bundledTrustManager;
      final X509TrustManager compositeTrustManager = new X509TrustManager() {
        @Override
        public void checkClientTrusted(X509Certificate[] chain, String authType) throws CertificateException {
          try {
            defaultTrustManager.checkClientTrusted(chain, authType);
          } catch (CertificateException platformFailure) {
            fallbackTrustManager.checkClientTrusted(chain, authType);
          }
        }

        @Override
        public void checkServerTrusted(X509Certificate[] chain, String authType) throws CertificateException {
          try {
            defaultTrustManager.checkServerTrusted(chain, authType);
          } catch (CertificateException platformFailure) {
            fallbackTrustManager.checkServerTrusted(chain, authType);
          }
        }

        @Override
        public X509Certificate[] getAcceptedIssuers() {
          X509Certificate[] defaultIssuers = defaultTrustManager.getAcceptedIssuers();
          X509Certificate[] fallbackIssuers = fallbackTrustManager.getAcceptedIssuers();
          X509Certificate[] issuers = new X509Certificate[defaultIssuers.length + fallbackIssuers.length];
          System.arraycopy(defaultIssuers, 0, issuers, 0, defaultIssuers.length);
          System.arraycopy(fallbackIssuers, 0, issuers, defaultIssuers.length, fallbackIssuers.length);
          return issuers;
        }
      };

      final TrustManager[] trustManagers = new TrustManager[] { compositeTrustManager };
      final SSLContext sslContext = SSLContext.getInstance("TLS");
      sslContext.init(null, trustManagers, new SecureRandom());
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
index 6a3422e..064aa9d 100644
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
@@ -37,7 +38,11 @@ import java.io.FileOutputStream;
 import java.io.IOException;
 import java.io.InputStream;
 import java.io.UnsupportedEncodingException;
+import java.security.KeyStore;
+import java.security.SecureRandom;
 import java.security.cert.CertificateException;
+import java.security.cert.CertificateFactory;
+import java.security.cert.X509Certificate;
 import java.util.ArrayList;
 import java.util.Collections;
 import java.util.List;
@@ -45,11 +50,10 @@ import java.util.concurrent.TimeUnit;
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
@@ -117,46 +121,87 @@ public class SMTHHelper {
     return result;
   }
 
-  // https://stackoverflow.com/questions/25509296/trusting-all-certificates-with-okhttp
+  // Builds the HTTPS client with platform trust and the bundled legacy-device root fallback.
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
+      platformTrustManagerFactory.init((KeyStore) null);
+      X509TrustManager platformTrustManager = null;
+      for (TrustManager trustManager : platformTrustManagerFactory.getTrustManagers()) {
+        if (trustManager instanceof X509TrustManager) {
+          platformTrustManager = (X509TrustManager) trustManager;
+          break;
+        }
+      }
+      if (platformTrustManager == null) {
+        throw new CertificateException("No platform X509TrustManager available");
+      }
 
-            @Override
-            public void checkServerTrusted(java.security.cert.X509Certificate[] chain, String authType)
-                throws CertificateException {
-            }
+      CertificateFactory certificateFactory = CertificateFactory.getInstance("X.509");
+      X509Certificate rootCertificate;
+      try (InputStream certificateInput = SMTHApplication.getAppContext().getResources()
+          .openRawResource(R.raw.tls_root_isrg_root_x1)) {
+        rootCertificate = (X509Certificate) certificateFactory.generateCertificate(certificateInput);
+      }
 
-            @Override
-            public java.security.cert.X509Certificate[] getAcceptedIssuers() {
-              return new java.security.cert.X509Certificate[] {};
-            }
+      KeyStore bundledKeyStore = KeyStore.getInstance(KeyStore.getDefaultType());
+      bundledKeyStore.load(null, null);
+      bundledKeyStore.setCertificateEntry("isrg-root-x1", rootCertificate);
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
+        throw new CertificateException("No bundled-root X509TrustManager available");
+      }
+
+      final X509TrustManager defaultTrustManager = platformTrustManager;
+      final X509TrustManager fallbackTrustManager = bundledTrustManager;
+      final X509TrustManager compositeTrustManager = new X509TrustManager() {
+        @Override
+        public void checkClientTrusted(X509Certificate[] chain, String authType) throws CertificateException {
+          try {
+            defaultTrustManager.checkClientTrusted(chain, authType);
+          } catch (CertificateException platformFailure) {
+            fallbackTrustManager.checkClientTrusted(chain, authType);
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
+            defaultTrustManager.checkServerTrusted(chain, authType);
+          } catch (CertificateException platformFailure) {
+            fallbackTrustManager.checkServerTrusted(chain, authType);
+          }
+        }
 
-      OkHttpClient.Builder builder = new OkHttpClient.Builder();
-      builder.sslSocketFactory(sslSocketFactory, (X509TrustManager) trustAllCerts[0]);
-      builder.hostnameVerifier(new HostnameVerifier() {
         @Override
-        public boolean verify(String hostname, SSLSession session) {
-          return true;
+        public X509Certificate[] getAcceptedIssuers() {
+          X509Certificate[] defaultIssuers = defaultTrustManager.getAcceptedIssuers();
+          X509Certificate[] fallbackIssuers = fallbackTrustManager.getAcceptedIssuers();
+          X509Certificate[] issuers = new X509Certificate[defaultIssuers.length + fallbackIssuers.length];
+          System.arraycopy(defaultIssuers, 0, issuers, 0, defaultIssuers.length);
+          System.arraycopy(fallbackIssuers, 0, issuers, defaultIssuers.length, fallbackIssuers.length);
+          return issuers;
         }
-      });
+      };
 
-      OkHttpClient okHttpClient = builder.build();
-      return okHttpClient;
+      final TrustManager[] trustManagers = new TrustManager[] { compositeTrustManager };
+      final SSLContext sslContext = SSLContext.getInstance("TLS");
+      sslContext.init(null, trustManagers, new SecureRandom());
+      final SSLSocketFactory sslSocketFactory = sslContext.getSocketFactory();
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
