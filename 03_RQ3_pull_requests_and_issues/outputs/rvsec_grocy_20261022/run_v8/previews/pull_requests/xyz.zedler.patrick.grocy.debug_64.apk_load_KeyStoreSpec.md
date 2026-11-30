<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Separate keystore initialization from file loading

**Repository:** `patzly/grocy-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `efa4a0003ff0` |
| Solution revision | `cab22cb529` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `b72a83447a8aa873a82bf0f54e80763a793ff47c` |

**An earlier run already published a pull request for this finding: https://github.com/patzly/grocy-android/pull/1013.** Publishing this revision would open a second one, so it is refused unless `--allow-duplicate-pr` is passed. Update the existing pull request instead.

**Notes before approving** (for you; not part of the pull request):

- compatibility_contract: A reviewer must confirm that callers or external consumers do not rely on load(true) creating and persisting an empty BKS file before the first entry is stored. The proposed order-compliant behavior defers that observable file creation; the examined scope does not establish the persisted-file contract.
- runtime_behavior: Validate on a deployed Android/BKS-provider environment that the absent-file path remains usable through the first entry write and a subsequent reload, and that an existing BKS file still loads. The pipeline does not run instrumentation tests or exercise the provider on a device.
- Confirm that no caller or external consumer relies on load(true) creating and persisting an empty BKS file before any entry is written; the repaired lifecycle defers that observable file creation.
- On a deployed Android environment with the app's BKS provider, validate: (1) an existing BKS file loads and its entries remain retrievable, and (2) an absent-file initialization can store a first entry and subsequently reload it.
- Because repository_has_test_source_set is false, reviewer checklist: run the patched module Gradle build, unit-test task, Android-test source compilation, and deterministic source-level recheck for both KeyStoreSpec order predicates.
- Because repository_has_test_source_set is false, reviewer checklist: exercise existing-file loading and entry retrieval, plus absent-file initialization followed by first-entry storage and reload, using the deployed BKS provider.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding efa4a0003ff0
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: A reviewer must confirm that callers or external consumers do not rely on load(true) creating and persisting an empty BKS file before the first entry is stored. The proposed order-compliant behavior defers that observable file creation; the examined scope does not establish the persisted-file contract.

---

I found that `load()` initializes a `KeyStore` and then loads it from the file, producing two loads on the same instance. On the missing-file route, `save()` can also store the initialized keystore before an entry is set. These call sequences do not follow the `KeyStoreSpec` usage rule.

I made missing-file initialization and existing-file loading exclusive, and missing files now fail when creation is not requested. `storeKey()` initializes a missing keystore, sets its first entry, then saves it. This preserves missing-file failure behavior and first-entry creation. The same change also resolves the reported `save()` call sequence.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java` — `load`

````java
  /**
   * Load keystore from file using password
   *
   * @param createNew create file with empty keystore if it does not exist; fail otherwise
   */
  public void load(boolean createNew) throws IOException, KeyStoreException {
    loadedVersion = -1;
    Log.d(TAG, "load(file=" + file + ", createNew=" + createNew + ")");
    keyStore = KeyStore.getInstance("BKS");
    if (!file.exists()) {
      if (!createNew) {
        throw new KeyStoreException(
            "Could not load keystore from file", new java.io.FileNotFoundException(file.toString()));
      }
      // Initialize empty keystore
      try {
        keyStore.load(null, null);
      } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
        throw new KeyStoreException("Could not create empty keystore");
      }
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

#### `app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java` — `storeKey`

````java
  /**
   * Reload keystore from file, store private key in keystore, and save keystore back to file
   *
   * @param alias alias of the entry
   * @param key   private key of the entry
   * @param chain certificate chain of the entry
   */
  public void storeKey(@NonNull String alias, @NonNull PrivateKey key,
      Collection<X509Certificate> chain) throws IOException, KeyStoreException {
    Log.d(TAG, "storeKey(alias=" + alias + ", chain=" + getCertificateSubjects(chain) + ")");
    // Reload the existing keystore or initialize one for the first entry
    load(!file.exists());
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
index 5bc6c9f..d17abd7 100644
--- a/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
+++ b/app/src/main/java/xyz/zedler/patrick/grocy/ssl/ikm/X509KeyStoreFile.java
@@ -79,16 +79,19 @@ public class X509KeyStoreFile {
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
-      save();
+    if (!file.exists()) {
+      if (!createNew) {
+        throw new KeyStoreException(
+            "Could not load keystore from file", new java.io.FileNotFoundException(file.toString()));
+      }
+      // Initialize empty keystore
+      try {
+        keyStore.load(null, null);
+      } catch (NoSuchAlgorithmException | CertificateException | IOException e) {
+        throw new KeyStoreException("Could not create empty keystore");
+      }
+      return;
     }
     // Load keystore from file
     InputStream is = null;
@@ -275,8 +278,8 @@ public class X509KeyStoreFile {
   public void storeKey(@NonNull String alias, @NonNull PrivateKey key,
       Collection<X509Certificate> chain) throws IOException, KeyStoreException {
     Log.d(TAG, "storeKey(alias=" + alias + ", chain=" + getCertificateSubjects(chain) + ")");
-    // Reload keystore from file
-    load(false);
+    // Reload the existing keystore or initialize one for the first entry
+    load(!file.exists());
     // Store private key in keystore
     KeyStore.ProtectionParameter protection = new KeyStore.PasswordProtection(
         password.toCharArray());
````
