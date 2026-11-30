<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Initialize missing keystores before storing key entries

**Repository:** `patzly/grocy-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `efa4a0003ff0` |
| Solution revision | `e4c3d870da` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `8b5784ad6f6fee28fdcf52ea0b8fe30c9dfa64fe` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding efa4a0003ff0
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that `load` initialized and stored an empty BKS keystore when its file was missing, then loaded it again. That call order does not follow the KeyStoreSpec rule: an empty keystore was stored before any entry was set.

I now leave a newly created keystore in memory and return from `load(true)`. `storeKey` uses that path, sets the key entry, and then performs the first save. This also resolves the same KeyStoreSpec order issue in `save`. The change keeps the BKS type, password handling, and existing file-loading path unchanged.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java` — `load(boolean)`

````java
  /**
   * Load keystore from file using password
   *
   * @param createNew initialize an empty in-memory keystore if the file does not exist; fail
   *                  otherwise
   */
  public void load(boolean createNew) throws IOException, KeyStoreException {
    loadedVersion = -1;
    Log.d(TAG, "load(file=" + file + ", createNew=" + createNew + ")");
    keyStore = KeyStore.getInstance("BKS");
    if (!file.exists() && createNew) {
      try {
        keyStore.load(null, null);
      } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
        throw new KeyStoreException("Could not create empty keystore");
      }
      return;
    }
    InputStream is = null;
    try {
      is = new java.io.FileInputStream(file);
      keyStore.load(is, password.toCharArray());
      // Get loaded version from shared preferences
      if (sharedPrefs != null) {
        loadedVersion = sharedPrefs.getLong(sharedPrefVersionKey(), -1);
      }
    } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
      throw new KeyStoreException("Could not load keystore from file", e);
    } finally {
      if (is != null) {
        try {
          is.close();
        } catch (IOException e) {
          Log.w(TAG, "load(file=" + file + ") - exception closing input stream", e);
        }
      }
    }
  }
````

#### `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java` — `storeKey(String, PrivateKey, Collection<X509Certificate>)`

````java
  /**
   * Load keystore from file or initialize a missing keystore, store private key in keystore, and
   * save keystore back to file
   *
   * @param alias alias of the entry
   * @param key   private key of the entry
   * @param chain certificate chain of the entry
   */
  public void storeKey(@NonNull String alias, @NonNull PrivateKey key,
      Collection<X509Certificate> chain) throws IOException, KeyStoreException {
    Log.d(TAG, "storeKey(alias=" + alias + ", chain=" + getCertificateSubjects(chain) + ")");
    // Reload keystore from file or initialize a missing keystore
    load(true);
    // Store private key in keystore
    KeyStore.ProtectionParameter protection = new KeyStore.PasswordProtection(
        password.toCharArray());
    KeyStore.PrivateKeyEntry entry;
    entry = new KeyStore.PrivateKeyEntry(key, chain.toArray(new X509Certificate[0]));
    keyStore.setEntry(alias, entry, protection);
    // Save keystore to file
    save();
  }
````

### Unified diff

````diff
diff --git a/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java b/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
index 5bc6c9f..fd17f76 100644
--- a/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
+++ b/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
@@ -74,23 +74,21 @@ public class X509KeyStoreFile {
   /**
    * Load keystore from file using password
    *
-   * @param createNew create file with empty keystore if it does not exist; fail otherwise
+   * @param createNew initialize an empty in-memory keystore if the file does not exist; fail
+   *                  otherwise
    */
   public void load(boolean createNew) throws IOException, KeyStoreException {
     loadedVersion = -1;
     Log.d(TAG, "load(file=" + file + ", createNew=" + createNew + ")");
-    // Initialize empty keystore
     keyStore = KeyStore.getInstance("BKS");
-    try {
-      keyStore.load(null, null);
-    } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
-      throw new KeyStoreException("Could not create empty keystore");
-    }
-    // Save new keystore if file does not exist
     if (!file.exists() && createNew) {
-      save();
+      try {
+        keyStore.load(null, null);
+      } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
+        throw new KeyStoreException("Could not create empty keystore");
+      }
+      return;
     }
-    // Load keystore from file
     InputStream is = null;
     try {
       is = new java.io.FileInputStream(file);
@@ -266,7 +264,8 @@ public class X509KeyStoreFile {
   }
 
   /**
-   * Reload keystore from file, store private key in keystore, and save keystore back to file
+   * Load keystore from file or initialize a missing keystore, store private key in keystore, and
+   * save keystore back to file
    *
    * @param alias alias of the entry
    * @param key   private key of the entry
@@ -275,8 +274,8 @@ public class X509KeyStoreFile {
   public void storeKey(@NonNull String alias, @NonNull PrivateKey key,
       Collection<X509Certificate> chain) throws IOException, KeyStoreException {
     Log.d(TAG, "storeKey(alias=" + alias + ", chain=" + getCertificateSubjects(chain) + ")");
-    // Reload keystore from file
-    load(false);
+    // Reload keystore from file or initialize a missing keystore
+    load(true);
     // Store private key in keystore
     KeyStore.ProtectionParameter protection = new KeyStore.PasswordProtection(
         password.toCharArray());
````
