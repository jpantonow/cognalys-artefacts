<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Remove preliminary KeyStore load before file loading

**Repository:** `patzly/grocy-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `efa4a0003ff0` |
| Solution revision | `d142192797` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `3a31f8cf729475edc5d1b53a3063ee7ca00ac5ce` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding efa4a0003ff0
```

This flag is a publication authorization; build success alone does not approve the finding.

---

`X509KeyStoreFile.load` created a BKS `KeyStore`, loaded an empty store, then loaded the keystore file into the same instance. This violates the `KeyStoreSpec` usage rule, which permits one `Load` after `Get` before read/write repetitions.

I removed the preliminary empty-store load and kept the BKS instance, file-backed load, password conversion, and surrounding control flow unchanged. This is safe because the file-backed load remains the single load performed on the new `KeyStore` instance.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java` — `X509KeyStoreFile.load(boolean)`

````java
  public void load(boolean createNew) throws IOException, KeyStoreException {
    loadedVersion = -1;
    Log.d(TAG, "load(file=" + file + ", createNew=" + createNew + ")");
    keyStore = KeyStore.getInstance("BKS");
    // Save new keystore if file does not exist
    if (!file.exists() && createNew) {
      save();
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
index 5bc6c9f..bceea89 100644
--- a/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
+++ b/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
@@ -79,13 +79,7 @@ public class X509KeyStoreFile {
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
     // Save new keystore if file does not exist
     if (!file.exists() && createNew) {
       save();
````
