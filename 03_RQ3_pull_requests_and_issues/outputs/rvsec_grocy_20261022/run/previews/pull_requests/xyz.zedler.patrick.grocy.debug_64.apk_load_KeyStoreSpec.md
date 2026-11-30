<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Separate empty keystore creation from file loading

**Repository:** `patzly/grocy-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `efa4a0003ff0` |
| Solution revision | `c96f4938a0` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `6af38387b7d50a8d52cafae62ab531224f2f9868` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding efa4a0003ff0
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that `X509KeyStoreFile.load` initialized an empty BKS keystore and then loaded the file into that same `KeyStore` instance. This calls `load` twice after creating one instance, which KeyStoreSpec does not allow.

I split the paths: a missing file is initialized and saved only when `createNew` is true, while an existing file is loaded directly. Missing files without `createNew` now throw the existing load error. This preserves new-keystore persistence and existing-file loading without making two `load` calls on one instance.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java` — `X509KeyStoreFile.load`

````java
  public void load(boolean createNew) throws IOException, KeyStoreException {
    loadedVersion = -1;
    Log.d(TAG, "load(file=" + file + ", createNew=" + createNew + ")");
    keyStore = KeyStore.getInstance("BKS");
    if (!file.exists()) {
      if (!createNew) {
        throw new KeyStoreException("Could not load keystore from file",
            new IOException("Keystore file does not exist: " + file));
      }
      // Initialize and save a new empty keystore.
      try {
        keyStore.load(null, null);
      } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
        throw new KeyStoreException("Could not create empty keystore");
      }
      save();
      return;
    }

    // Load keystore from existing file.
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

### Unified diff

````diff
diff --git a/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java b/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
index 5bc6c9f..db88488 100644
--- a/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
+++ b/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
@@ -79,18 +79,23 @@ public class X509KeyStoreFile {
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
-    if (!file.exists() && createNew) {
+    if (!file.exists()) {
+      if (!createNew) {
+        throw new KeyStoreException("Could not load keystore from file",
+            new IOException("Keystore file does not exist: " + file));
+      }
+      // Initialize and save a new empty keystore.
+      try {
+        keyStore.load(null, null);
+      } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
+        throw new KeyStoreException("Could not create empty keystore");
+      }
       save();
+      return;
     }
-    // Load keystore from file
+
+    // Load keystore from existing file.
     InputStream is = null;
     try {
       is = new java.io.FileInputStream(file);
````
