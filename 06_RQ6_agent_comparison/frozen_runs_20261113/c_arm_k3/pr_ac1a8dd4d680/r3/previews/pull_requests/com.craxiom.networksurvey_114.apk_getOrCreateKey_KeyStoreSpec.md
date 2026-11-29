<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Read the AndroidKeyStore key directly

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
| Commit | `03d66de49350eb6e900d24bc30fa39efe1a4380e` |

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding ac1a8dd4d680
```

---

Today, `CryptoManager.getOrCreateKey` reads the AndroidKeyStore entry for an alias and creates a key if the entry is missing or is not a secret-key entry. RVSec reported that the `KeyStore` read calls `getEntry` without the subsequent `getKey` its rule requires.

I replaced the entry read with `getKey` using the same alias and null password. This retains AndroidKeyStore and the existing key, while preserving the fallback for a missing or non-secret key.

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
