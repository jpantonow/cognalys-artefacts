<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Defer new keystore writes until an entry is added

**Repository:** `patzly/grocy-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `ed9c7d525627` |
| Solution revision | `79994b9e63` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `e174d1e46ad3c8ce1e4a6acbf3c7f1b2775ebb85` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding ed9c7d525627
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Today, `load(true)` initializes a BKS keystore, saves the empty keystore, and then reloads it. That calls `Store` after `Get` and `Load` but before `SetEntry`, which does not follow the `KeyStoreSpec` usage rule.

I keep a newly initialized keystore in memory until its first entry is written, and update `storeKey` to initialize absent files before adding that entry and saving. Existing keystore files still reload before updates, and the BKS format and existing save path remain unchanged.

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
    // Keep a newly initialized keystore in memory until an entry is written.
    if (!file.exists() && createNew) {
      return;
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

#### `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java` — `storeKey(String, PrivateKey, Collection<X509Certificate>)`

````java
  public void storeKey(@NonNull String alias, @NonNull PrivateKey key,
      Collection<X509Certificate> chain) throws IOException, KeyStoreException {
    Log.d(TAG, "storeKey(alias=" + alias + ", chain=" + getCertificateSubjects(chain) + ")");
    // Reload an existing keystore; initialize an absent one before writing its first entry.
    if (file.exists() || keyStore == null) {
      load(!file.exists());
    }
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
index 5bc6c9f..d9750ed 100644
--- a/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
+++ b/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
@@ -86,9 +86,9 @@ public class X509KeyStoreFile {
     } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
       throw new KeyStoreException("Could not create empty keystore");
     }
-    // Save new keystore if file does not exist
+    // Keep a newly initialized keystore in memory until an entry is written.
     if (!file.exists() && createNew) {
-      save();
+      return;
     }
     // Load keystore from file
     InputStream is = null;
@@ -275,8 +275,10 @@ public class X509KeyStoreFile {
   public void storeKey(@NonNull String alias, @NonNull PrivateKey key,
       Collection<X509Certificate> chain) throws IOException, KeyStoreException {
     Log.d(TAG, "storeKey(alias=" + alias + ", chain=" + getCertificateSubjects(chain) + ")");
-    // Reload keystore from file
-    load(false);
+    // Reload an existing keystore; initialize an absent one before writing its first entry.
+    if (file.exists() || keyStore == null) {
+      load(!file.exists());
+    }
     // Store private key in keystore
     KeyStore.ProtectionParameter protection = new KeyStore.PasswordProtection(
         password.toCharArray());
````
