<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Retrieve the secret key directly from the KeyStore

**Repository:** `yogeshpaliyal/KeyPass`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `921d8b6fac16` |
| Solution revision | `c7e7b1f4f2` |
| Preview status | `READY_FOR_PUBLICATION` |
| Manual review required | `no` |
| Auto-apply allowed | `yes` |
| Publication allowed by analysis | `yes` |
| Build validation | `success` |
| Commit | `60f597da2d35d39ec87e70a03a6cefa5def4c538` |

This artifact is marked ready for publication.

---

`getKey` currently reads the `"secret"` entry with `getEntry` and extracts its secret key. That call sequence is not accepted by the KeyStoreSpec usage rule.

I changed it to retrieve the key directly with `keyStore.getKey("secret", null)` and retain the existing `createKey()` fallback. This keeps the method’s return behavior while using the accepted KeyStore access pattern.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

<details>
<summary>Original method</summary>

````kotlin
    private fun getKey(): SecretKey {
        val existingKey = keyStore.getEntry("secret", null) as? KeyStore.SecretKeyEntry
        return existingKey?.secretKey ?: createKey()
    }
````

</details>

### Corrected method

````kotlin
private fun getKey(): SecretKey {
    return keyStore.getKey("secret", null) as? SecretKey ?: createKey()
}
````

### Unified diff

````diff
diff --git a/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt b/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
index 78e0569..e083ea2 100644
--- a/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
+++ b/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
@@ -17,8 +17,7 @@ class CryptoManager {
     }
 
     private fun getKey(): SecretKey {
-        val existingKey = keyStore.getEntry("secret", null) as? KeyStore.SecretKeyEntry
-        return existingKey?.secretKey ?: createKey()
+        return keyStore.getKey("secret", null) as? SecretKey ?: createKey()
     }
 
     private fun createKey(): SecretKey {
````
