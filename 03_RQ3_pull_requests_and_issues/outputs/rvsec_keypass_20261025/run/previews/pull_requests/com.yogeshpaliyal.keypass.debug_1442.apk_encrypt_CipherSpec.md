<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use AndroidKeyStore explicitly for AES key generation

**Repository:** `yogeshpaliyal/KeyPass`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `013d2748f3f8` |
| Solution revision | `32d15813c1` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `92f2723a4d962d0c4f423450086a969b0b34b951` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 013d2748f3f8
```

This flag is a publication authorization; build success alone does not approve the finding.

---

`encrypt` initializes its ciphers with `getKey()`, but CipherSpec does not recognize that value as coming from an accepted key producer. CipherSpec also rejects the existing `AES/CBC/PKCS7` transformation; this change leaves that transformation unchanged.

I now create keys with the explicit `AndroidKeyStore` provider and use one shared alias for creation and retrieval. Existing aliases are retrieved without generating a new key, while first use still creates the same `secret` alias. This is safe because it preserves the stored alias and key-creation parameters.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt` — `CryptoManager.getKey, CryptoManager.createKey`

````kotlin
    private fun getKey(): SecretKey {
        if (keyStore.containsAlias(KEY_ALIAS)) {
            return keyStore.getKey(KEY_ALIAS, null) as? SecretKey
                ?: throw IllegalStateException("AndroidKeyStore alias is not an AES secret key")
        }
        return createKey()
    }

    private fun createKey(): SecretKey {
        return KeyGenerator.getInstance(ALGORITHM, ANDROID_KEY_STORE).apply {
            init(
                KeyGenParameterSpec.Builder(
                    KEY_ALIAS,
                    KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT
                )
                    .setBlockModes(BLOCK_MODE)
                    .setEncryptionPaddings(PADDING)
                    .setUserAuthenticationRequired(false)
                    .setRandomizedEncryptionRequired(true)
                    .build()
            )
        }.generateKey()
    }
````

#### `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt` — `CryptoManager companion constants`

````kotlin
    companion object {
        private const val ANDROID_KEY_STORE = "AndroidKeyStore"
        private const val KEY_ALIAS = "secret"
        private const val ALGORITHM = KeyProperties.KEY_ALGORITHM_AES
        private const val BLOCK_MODE = KeyProperties.BLOCK_MODE_CBC
        private const val PADDING = KeyProperties.ENCRYPTION_PADDING_PKCS7
        private const val TRANSFORMATION = "$ALGORITHM/$BLOCK_MODE/$PADDING"
    }
````

### Unified diff

````diff
diff --git a/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt b/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
index 78e0569..e94c84c 100644
--- a/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
+++ b/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
@@ -17,15 +17,18 @@ class CryptoManager {
     }
 
     private fun getKey(): SecretKey {
-        val existingKey = keyStore.getEntry("secret", null) as? KeyStore.SecretKeyEntry
-        return existingKey?.secretKey ?: createKey()
+        if (keyStore.containsAlias(KEY_ALIAS)) {
+            return keyStore.getKey(KEY_ALIAS, null) as? SecretKey
+                ?: throw IllegalStateException("AndroidKeyStore alias is not an AES secret key")
+        }
+        return createKey()
     }
 
     private fun createKey(): SecretKey {
-        return KeyGenerator.getInstance(ALGORITHM).apply {
+        return KeyGenerator.getInstance(ALGORITHM, ANDROID_KEY_STORE).apply {
             init(
                 KeyGenParameterSpec.Builder(
-                    "secret",
+                    KEY_ALIAS,
                     KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT
                 )
                     .setBlockModes(BLOCK_MODE)
@@ -92,6 +95,8 @@ class CryptoManager {
     }
 
     companion object {
+        private const val ANDROID_KEY_STORE = "AndroidKeyStore"
+        private const val KEY_ALIAS = "secret"
         private const val ALGORITHM = KeyProperties.KEY_ALGORITHM_AES
         private const val BLOCK_MODE = KeyProperties.BLOCK_MODE_CBC
         private const val PADDING = KeyProperties.ENCRYPTION_PADDING_PKCS7
````
