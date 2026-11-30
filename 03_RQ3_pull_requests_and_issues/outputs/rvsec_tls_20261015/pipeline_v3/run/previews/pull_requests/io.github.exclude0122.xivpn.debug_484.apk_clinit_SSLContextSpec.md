<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use platform TLS and certificate validation for subscriptions

**Repository:** `Exclude0122/xivpn`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `505d3a766276` |
| Solution revision | `442c8720b8` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `71bc04456c9c00ba28df19cafd50bc0e5a6d5984` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 505d3a766276
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `Utils.<clinit>` in `app/src/main/java/cn/gov/xivpn2/Utils.java`.

I now initialize the shared SSL context with negotiating `TLS` and the platform default X509 trust manager, and subscription requests use OkHttp’s default TLS configuration.

Previously, the static initializer requested `SSL`, which is not an allowed protocol value. It also defined a trust manager that accepted every certificate, while the subscription client could install that manager and an always-true hostname verifier.

I replaced the custom trust manager with the platform trust manager, reject initialization if no platform X509 trust manager is available, and removed the subscription no-verify path. This is safe because the subscription client now relies on OkHttp’s normal certificate-chain and hostname validation.

`SSLContextSpec` is the name of the specific usage rule that was checked.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`:app:assembleArm64_v8aDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on static analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/cn/gov/xivpn2/Utils.java` — `TLS security imports`

````java
import java.security.KeyManagementException;
import java.security.KeyStore;
import java.security.KeyStoreException;
import java.security.NoSuchAlgorithmException;
````

#### `app/src/main/java/cn/gov/xivpn2/Utils.java` — `TLS trust-manager imports`

````java
import javax.net.ssl.SSLContext;
import javax.net.ssl.SSLSocketFactory;
import javax.net.ssl.TrustManager;
import javax.net.ssl.TrustManagerFactory;
import javax.net.ssl.X509TrustManager;
````

#### `app/src/main/java/cn/gov/xivpn2/Utils.java` — `Utils static TLS initialization, `sslSocketFactory`, and `trustManager` setup`

````java
    public static final TrustManager[] trustAllCerts;

    private static final SSLContext trustAllSslContext;

    static {
        try {
            TrustManagerFactory trustManagerFactory = TrustManagerFactory.getInstance(
                    TrustManagerFactory.getDefaultAlgorithm());
            trustManagerFactory.init((KeyStore) null);

            X509TrustManager platformTrustManager = null;
            for (TrustManager trustManager : trustManagerFactory.getTrustManagers()) {
                if (trustManager instanceof X509TrustManager) {
                    platformTrustManager = (X509TrustManager) trustManager;
                    break;
                }
            }
            if (platformTrustManager == null) {
                throw new NoSuchAlgorithmException("No platform X509TrustManager available");
            }

            trustAllCerts = new TrustManager[]{platformTrustManager};
            trustAllSslContext = SSLContext.getInstance("TLS");
            trustAllSslContext.init(null, trustAllCerts, new java.security.SecureRandom());
        } catch (NoSuchAlgorithmException | KeyManagementException | KeyStoreException e) {
            throw new RuntimeException(e);
        }
    }

    public static final SSLSocketFactory trustAllSslSocketFactory = trustAllSslContext.getSocketFactory();
````

#### `app/src/main/java/cn/gov/xivpn2/service/SubscriptionWork.java` — `PreferenceManager import`

````java
// Deleted: PreferenceManager import
````

#### `app/src/main/java/cn/gov/xivpn2/service/SubscriptionWork.java` — `X509TrustManager import`

````java
// Deleted: X509TrustManager import
````

#### `app/src/main/java/cn/gov/xivpn2/service/SubscriptionWork.java` — `Utils import`

````java
// Deleted: Utils import
````

#### `app/src/main/java/cn/gov/xivpn2/service/SubscriptionWork.java` — `SubscriptionWork OkHttpClient builder configuration branch`

````java
        OkHttpClient client = new OkHttpClient.Builder().build();
````

### Unified diff

````diff
diff --git a/app/src/main/java/cn/gov/xivpn2/Utils.java b/app/src/main/java/cn/gov/xivpn2/Utils.java
index ef22fe5..4ff4ddc 100644
--- a/app/src/main/java/cn/gov/xivpn2/Utils.java
+++ b/app/src/main/java/cn/gov/xivpn2/Utils.java
@@ -7,8 +7,9 @@ import java.io.IOException;
 import java.io.PrintWriter;
 import java.io.StringWriter;
 import java.security.KeyManagementException;
+import java.security.KeyStore;
+import java.security.KeyStoreException;
 import java.security.NoSuchAlgorithmException;
-import java.security.cert.CertificateException;
 import java.util.zip.CRC32;
 import java.util.zip.ZipEntry;
 import java.util.zip.ZipOutputStream;
@@ -16,6 +17,7 @@ import java.util.zip.ZipOutputStream;
 import javax.net.ssl.SSLContext;
 import javax.net.ssl.SSLSocketFactory;
 import javax.net.ssl.TrustManager;
+import javax.net.ssl.TrustManagerFactory;
 import javax.net.ssl.X509TrustManager;
 
 public class Utils {
@@ -69,28 +71,31 @@ public class Utils {
         return sw.toString();
     }
 
-    public static final TrustManager[] trustAllCerts = new TrustManager[]{new X509TrustManager() {
-        @Override
-        public void checkClientTrusted(java.security.cert.X509Certificate[] chain, String authType) throws CertificateException {
-        }
-
-        @Override
-        public void checkServerTrusted(java.security.cert.X509Certificate[] chain, String authType) throws CertificateException {
-        }
-
-        @Override
-        public java.security.cert.X509Certificate[] getAcceptedIssuers() {
-            return new java.security.cert.X509Certificate[]{};
-        }
-    }};
+    public static final TrustManager[] trustAllCerts;
 
     private static final SSLContext trustAllSslContext;
 
     static {
         try {
-            trustAllSslContext = SSLContext.getInstance("SSL");
+            TrustManagerFactory trustManagerFactory = TrustManagerFactory.getInstance(
+                    TrustManagerFactory.getDefaultAlgorithm());
+            trustManagerFactory.init((KeyStore) null);
+
+            X509TrustManager platformTrustManager = null;
+            for (TrustManager trustManager : trustManagerFactory.getTrustManagers()) {
+                if (trustManager instanceof X509TrustManager) {
+                    platformTrustManager = (X509TrustManager) trustManager;
+                    break;
+                }
+            }
+            if (platformTrustManager == null) {
+                throw new NoSuchAlgorithmException("No platform X509TrustManager available");
+            }
+
+            trustAllCerts = new TrustManager[]{platformTrustManager};
+            trustAllSslContext = SSLContext.getInstance("TLS");
             trustAllSslContext.init(null, trustAllCerts, new java.security.SecureRandom());
-        } catch (NoSuchAlgorithmException | KeyManagementException e) {
+        } catch (NoSuchAlgorithmException | KeyManagementException | KeyStoreException e) {
             throw new RuntimeException(e);
         }
     }
diff --git a/app/src/main/java/cn/gov/xivpn2/service/SubscriptionWork.java b/app/src/main/java/cn/gov/xivpn2/service/SubscriptionWork.java
index 90006a1..e358a2b 100644
--- a/app/src/main/java/cn/gov/xivpn2/service/SubscriptionWork.java
+++ b/app/src/main/java/cn/gov/xivpn2/service/SubscriptionWork.java
@@ -13,7 +13,6 @@ import android.util.Base64;
 import android.util.Log;
 
 import androidx.annotation.NonNull;
-import androidx.preference.PreferenceManager;
 import androidx.work.ForegroundInfo;
 import androidx.work.Worker;
 import androidx.work.WorkerParameters;
@@ -28,12 +27,10 @@ import java.io.IOException;
 import java.nio.charset.StandardCharsets;
 import java.util.UUID;
 
-import javax.net.ssl.X509TrustManager;
 
 import cn.gov.xivpn2.BuildConfig;
 import cn.gov.xivpn2.NotificationID;
 import cn.gov.xivpn2.R;
-import cn.gov.xivpn2.Utils;
 import cn.gov.xivpn2.database.AppDatabase;
 import cn.gov.xivpn2.database.Proxy;
 import cn.gov.xivpn2.database.Rules;
@@ -84,15 +81,7 @@ public class SubscriptionWork extends Worker {
             return Result.success();
         }
 
-        OkHttpClient.Builder builder = new OkHttpClient.Builder();
-
-        if (PreferenceManager.getDefaultSharedPreferences(getApplicationContext()).getBoolean("subscription_no_verify", false)) {
-            Log.w(TAG, "subscription no verify");
-            builder.sslSocketFactory(Utils.trustAllSslSocketFactory, ((X509TrustManager) Utils.trustAllCerts[0]));
-            builder.hostnameVerifier((hostname, session) -> true);
-        }
-
-        OkHttpClient client = builder.build();
+        OkHttpClient client = new OkHttpClient.Builder().build();
         for (Subscription subscription : AppDatabase.getInstance().subscriptionDao().findAll()) {
 
             // skip if auto update is disabled and this is a scheduled run
````
