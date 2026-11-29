<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Read the existing secret key directly from AndroidKeyStore

**Repository:** `christianrowlands/android-network-survey`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `ac1a8dd4d680` |
| Solution revision | `0aacb515f2` |
| Preview status | `READY_FOR_PUBLICATION` |
| Manual review required | `no` |
| Auto-apply allowed | `yes` |
| Publication allowed by analysis | `yes` |
| Build validation | `success` |
| Commit | `bd69f26105918d5825fd9bdeabcf6e7143626e7d` |

This artifact is marked ready for publication.

---

In `CryptoManager.getOrCreateKey`, I found that the loaded AndroidKeyStore reads an entry for the existing alias. RVSec reports that the `KeyStore` read sequence calls `getEntry` without a subsequent `getKey` on the same object. This is a documented non-security mismatch.

I switched to `getKey` with the same alias and null password, keeping the fallback for a missing or non-secret key. The AndroidKeyStore and ciphertext format remain unchanged.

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
