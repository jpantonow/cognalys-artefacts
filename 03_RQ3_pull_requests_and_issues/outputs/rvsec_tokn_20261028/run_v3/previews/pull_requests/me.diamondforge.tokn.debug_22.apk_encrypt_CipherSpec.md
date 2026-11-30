<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Return newly generated AndroidKeyStore keys to encryption

**Repository:** `tokn-authenticator/tokn`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `ba5c9f8904ed` |
| Solution revision | `19518c1e4a` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `0b113e67ce00fc57270129964571365d41161a52` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding ba5c9f8904ed
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Affects `KeystoreManager.encrypt` in `core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt`.

Encryption now supplies a fresh `SecureRandom` source to `Cipher.init` and returns a newly created AndroidKeyStore key directly on first use. Existing aliases are still retrieved from the `KeyStore`.

I found that the prior first-use path generated a key, then re-read it before passing it to `Cipher.init`, so CipherSpec could not observe the key generator. I return the generated key directly while preserving the Base64 `IV || ciphertext` layout, so existing stored values retain their representation.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt` — `KeystoreManager imports`

````kotlin
import java.security.KeyStore
import java.security.SecureRandom
````

#### `core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt` — `KeystoreManager.encrypt`

````kotlin
    open fun encrypt(data: ByteArray): String {
        val key = getOrCreateKey()
        val cipher = Cipher.getInstance(TRANSFORMATION)
        val nonceSource = SecureRandom()
        cipher.init(Cipher.ENCRYPT_MODE, key, nonceSource)
        val iv = cipher.iv
        val encrypted = cipher.doFinal(data)
        val combined = iv + encrypted
        return Base64.encodeToString(combined, Base64.NO_WRAP)
    }
````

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
index 0f25e90..a9c3d29 100644
--- a/core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt
+++ b/core/security/src/main/java/me/diamondforge/tokn/security/KeystoreManager.kt
@@ -8,6 +8,7 @@ import android.util.Base64
 import androidx.core.content.edit
 import dagger.hilt.android.qualifiers.ApplicationContext
 import java.security.KeyStore
+import java.security.SecureRandom
 import javax.crypto.Cipher
 import javax.crypto.KeyGenerator
 import javax.crypto.SecretKey
@@ -52,7 +53,8 @@ open class KeystoreManager @Inject constructor(
     open fun encrypt(data: ByteArray): String {
         val key = getOrCreateKey()
         val cipher = Cipher.getInstance(TRANSFORMATION)
-        cipher.init(Cipher.ENCRYPT_MODE, key)
+        val nonceSource = SecureRandom()
+        cipher.init(Cipher.ENCRYPT_MODE, key, nonceSource)
         val iv = cipher.iv
         val encrypted = cipher.doFinal(data)
         val combined = iv + encrypted
@@ -70,22 +72,23 @@ open class KeystoreManager @Inject constructor(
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
