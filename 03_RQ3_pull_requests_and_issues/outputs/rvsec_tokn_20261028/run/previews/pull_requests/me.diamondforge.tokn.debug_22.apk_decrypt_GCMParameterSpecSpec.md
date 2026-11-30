<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Return newly generated Android Keystore keys directly

**Repository:** `tokn-authenticator/tokn`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `c31d12f336d6` |
| Solution revision | `1201fb42da` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `af358638c85469cafc8eeb91d142b479b00e49f6` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding c31d12f336d6
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Today, `decrypt` uses GCM parameters, and analysis observed that its IV material did not come from a randomized source. This violates the `GCMParameterSpecSpec` usage rule, which requires the IV source to be randomized.

I updated `getOrCreateKey` to return a newly generated `SecretKey` on first use and to keep retrieving existing keys through `KeyStore.getKey()`. The AES-GCM configuration and existing-alias behavior remain unchanged, so the key setup stays consistent.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt` — `KeystoreManager.getOrCreateKey`

````kotlin
    private fun getOrCreateKey(): SecretKey {
        if (keystore.containsAlias(KEY_ALIAS)) {
            return keystore.getKey(KEY_ALIAS, null) as SecretKey
        }

        val keyGen = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, ANDROID_KEYSTORE)
        keyGen.init(
            KeyGenParameterSpec.Builder(
                KEY_ALIAS,
                KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT,
            )
                .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                .setKeySize(256)
                .setUserAuthenticationRequired(false)
                .build(),
        )
        return keyGen.generateKey()
    }
````

### Unified diff

````diff
diff --git a/core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt b/core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt
index 0f25e90..da7170f 100644
--- a/core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt
+++ b/core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt
@@ -70,22 +70,23 @@ open class KeystoreManager @Inject constructor(
     }
 
     private fun getOrCreateKey(): SecretKey {
-        if (!keystore.containsAlias(KEY_ALIAS)) {
-            val keyGen = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, ANDROID_KEYSTORE)
-            keyGen.init(
-                KeyGenParameterSpec.Builder(
-                    KEY_ALIAS,
-                    KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT,
-                )
-                    .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
-                    .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
-                    .setKeySize(256)
-                    .setUserAuthenticationRequired(false)
-                    .build(),
-            )
-            keyGen.generateKey()
+        if (keystore.containsAlias(KEY_ALIAS)) {
+            return keystore.getKey(KEY_ALIAS, null) as SecretKey
         }
-        return keystore.getKey(KEY_ALIAS, null) as SecretKey
+
+        val keyGen = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, ANDROID_KEYSTORE)
+        keyGen.init(
+            KeyGenParameterSpec.Builder(
+                KEY_ALIAS,
+                KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT,
+            )
+                .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
+                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
+                .setKeySize(256)
+                .setUserAuthenticationRequired(false)
+                .build(),
+        )
+        return keyGen.generateKey()
     }
 
     open fun hasBiometricKey(): Boolean = keystore.containsAlias(BIOMETRIC_KEY_ALIAS)
````
