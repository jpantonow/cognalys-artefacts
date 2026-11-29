<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Look up the existing secret key with KeyStore.getKey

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
| Commit | `b0095a216357d3209b93f6d5aaf1dd29e8dd9345` |

**Notes before approving** (for you; not part of the pull request):

- runtime_behavior: Validate on an Android device that getKey retrieves the existing provider-backed secret key and that previously encrypted credentials still decrypt; also verify the missing-key creation path.
- On an Android device, verify that getKey retrieves the existing provider-backed key without replacing it and that credentials encrypted before the change still decrypt.
- On an Android device, verify that a missing key is created and can be used for encryption and decryption.
- Run the module build, existing unit tests, androidTest compilation, and the predicate recheck.
- Review assumption: no new unit test is planned because the changed key retrieval is observable through the Android keystore provider; device validation covers it.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding ac1a8dd4d680
```

Notes from the verdict after validation:

- On an Android device, verify that getKey retrieves the existing provider-backed key without replacing it and that credentials encrypted before the change still decrypt.
- On an Android device, verify that a missing key is created and can be used for encryption and decryption.
- Run the module build, existing unit tests, androidTest compilation, and the predicate recheck.
- Review assumption: no new unit test is planned because the changed key retrieval is observable through the Android keystore provider; device validation covers it.

---

`CryptoManager.getOrCreateKey` reads the existing secret key by alias with `KeyStore.getEntry`, or creates a key if no suitable entry exists. RVSec reported that its KeyStore rule requires a `getKey` call to complete that read sequence.

I replaced the entry lookup with `KeyStore.getKey`, keeping the same alias and null password. The fallback still creates a key when the lookup does not return a secret key.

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
