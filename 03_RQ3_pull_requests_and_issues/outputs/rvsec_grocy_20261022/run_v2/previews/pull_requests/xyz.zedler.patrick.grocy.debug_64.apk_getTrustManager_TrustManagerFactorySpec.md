<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Load Android system CAs for the default trust manager

**Repository:** `patzly/grocy-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `8d5828b7b73d` |
| Solution revision | `d719e2cb16` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `2d750306d70c6c6bf980f5ad19b5021e26feda69` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 8d5828b7b73d
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Affects `MemorizingTrustManager.getTrustManager` in `app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java`.

The default trust manager currently initializes its factory with a null `KeyStore` and requests the `X509` algorithm. The analysis rule requires an explicit generated `KeyStore` for factory initialization and permits `PKIX` or `SunX509` instead.

I now load Android’s `AndroidCAStore` for the default trust manager and use `PKIX`. I preserved the existing app trust-manager setup, manager selection, and error handling while making the system trust-anchor source explicit.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java` — `MemorizingTrustManager(Context)`

````java
  public MemorizingTrustManager(Context m) {
    init(m);
    this.appTrustManager = getTrustManager(appKeyStore);
    this.defaultTrustManager = getTrustManager(loadDefaultKeyStore());
  }
````

#### `app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java` — `getTrustManager(KeyStore)`

````java
  private KeyStore loadDefaultKeyStore() {
    try {
      KeyStore ks = KeyStore.getInstance("AndroidCAStore");
      ks.load(null, null);
      return ks;
    } catch (KeyStoreException | NoSuchAlgorithmException | CertificateException | IOException e) {
      Log.e(TAG, "loadDefaultKeyStore: ", e);
      return null;
    }
  }

  private X509TrustManager getTrustManager(KeyStore ks) {
    try {
      TrustManagerFactory tmf = TrustManagerFactory.getInstance("PKIX");
      tmf.init(ks);
      for (TrustManager t : tmf.getTrustManagers()) {
        if (t instanceof X509TrustManager) {
          return (X509TrustManager) t;
        }
      }
    } catch (Exception e) {
      Log.e(TAG, "getTrustManager: " + ks, e);
    }
    return null;
  }
````

### Unified diff

````diff
diff --git a/app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java b/app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java
index 9ed9e04..b701784 100644
--- a/app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java
+++ b/app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java
@@ -131,7 +131,7 @@ public class MemorizingTrustManager implements X509TrustManager {
   public MemorizingTrustManager(Context m) {
     init(m);
     this.appTrustManager = getTrustManager(appKeyStore);
-    this.defaultTrustManager = getTrustManager(null);
+    this.defaultTrustManager = getTrustManager(loadDefaultKeyStore());
   }
 
   private void init(Context context) {
@@ -191,9 +191,20 @@ public class MemorizingTrustManager implements X509TrustManager {
     return defaultTrustManager.getAcceptedIssuers();
   }
 
+  private KeyStore loadDefaultKeyStore() {
+    try {
+      KeyStore ks = KeyStore.getInstance("AndroidCAStore");
+      ks.load(null, null);
+      return ks;
+    } catch (KeyStoreException | NoSuchAlgorithmException | CertificateException | IOException e) {
+      Log.e(TAG, "loadDefaultKeyStore: ", e);
+      return null;
+    }
+  }
+
   private X509TrustManager getTrustManager(KeyStore ks) {
     try {
-      TrustManagerFactory tmf = TrustManagerFactory.getInstance("X509");
+      TrustManagerFactory tmf = TrustManagerFactory.getInstance("PKIX");
       tmf.init(ks);
       for (TrustManager t : tmf.getTrustManagers()) {
         if (t instanceof X509TrustManager) {
````
