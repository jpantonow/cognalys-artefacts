<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Avoid saving empty BKS keystores during load

**Repository:** `patzly/grocy-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `ed9c7d525627` |
| Solution revision | `9d3d4a0f57` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `8f7210819d08db360bf596ba31dbaebe29b803bd` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding ed9c7d525627
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that `load(boolean)` initialized a BKS keystore and, when creating a new file, saved it before any entry was set. That order breaks the `KeyStoreSpec` usage rule because the store call has no preceding entry update on that keystore.

I removed the `save()` call from the create-new branch while retaining the existing BKS initialization and file-loading flow. This avoids persisting an empty keystore during loading; persistence remains available through the path that sets an entry before saving.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java` — `load(boolean)`

````java
  public void load(boolean createNew) throws IOException, KeyStoreException {
    loadedVersion = -1;
    Log.d(TAG, "load(file=" + file + ", createNew=" + createNew + ")");
    // Initialize empty keystore
    keyStore = KeyStore.getInstance("BKS");
    try {
      keyStore.load(null, null);
    } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
      throw new KeyStoreException("Could not create empty keystore");
    }
    // Load keystore from file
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
index 5bc6c9f..08b6e6e 100644
--- a/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
+++ b/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
@@ -86,10 +86,6 @@ public class X509KeyStoreFile {
     } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
       throw new KeyStoreException("Could not create empty keystore");
     }
-    // Save new keystore if file does not exist
-    if (!file.exists() && createNew) {
-      save();
-    }
     // Load keystore from file
     InputStream is = null;
     try {
````
