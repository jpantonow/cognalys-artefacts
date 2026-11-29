<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Read the existing secret key with KeyStore.getKey

**Repository:** `christianrowlands/android-network-survey`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `ac1a8dd4d680` |
| Solution revision | `0aacb515f2` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `f79bbd7bbdc41d0d097126187e8a64f18b598229` |

**Notes before approving** (for you; not part of the pull request):

- runtime_behavior: Verify on a supported Android device that the revised lookup retrieves an existing key and decrypts previously stored credentials, and that a missing key is created as before. The pipeline does not run device tests.
- On a supported Android device, verify that an existing key is retrieved and decrypts credentials stored before the change, and that a missing key is created as before.
- Verify a new encrypt/decrypt round trip on Android.
- Run the module build, unit tests, androidTest compilation, and a sequence recheck.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding ac1a8dd4d680
```

Notes from the verdict after validation:

- On a supported Android device, verify that an existing key is retrieved and decrypts credentials stored before the change, and that a missing key is created as before.
- Verify a new encrypt/decrypt round trip on Android.
- Run the module build, unit tests, androidTest compilation, and a sequence recheck.

---

In `CryptoManager.getOrCreateKey`, the app reads an existing secret key from AndroidKeyStore or creates one if it is absent. RVSec reported that the KeyStore read sequence uses `getEntry` without the `getKey` its rule requires after loading the store.

I switched the read to `getKey`, retaining the alias, null protection parameter, and create-if-absent fallback. The key generation and ciphertext format remain unchanged.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:networksurvey:assembleCdrDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `networksurvey/src/main/java/com/craxiom/networksurvey/util/CryptoManager.kt` — `getOrCreateKey`

````kotlin
    private fun getOrCreateKey(): SecretKey {
        val existingKey = keyStore.getKey(KEY_ALIAS, null) as? SecretKey
        return existingKey ?: createKey()
    }
````

### Unified diff

````diff
diff --git a/networksurvey/src/main/java/com/craxiom/networksurvey/util/CryptoManager.kt b/networksurvey/src/main/java/com/craxiom/networksurvey/util/CryptoManager.kt
index f151c38..57227ec 100644
--- a/networksurvey/src/main/java/com/craxiom/networksurvey/util/CryptoManager.kt
+++ b/networksurvey/src/main/java/com/craxiom/networksurvey/util/CryptoManager.kt
@@ -36,8 +36,8 @@ class CryptoManager {
      * Get or create the encryption key
      */
     private fun getOrCreateKey(): SecretKey {
-        val existingKey = keyStore.getEntry(KEY_ALIAS, null) as? KeyStore.SecretKeyEntry
-        return existingKey?.secretKey ?: createKey()
+        val existingKey = keyStore.getKey(KEY_ALIAS, null) as? SecretKey
+        return existingKey ?: createKey()
     }
 
     /**
````
