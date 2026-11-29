<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use a fresh salt for each encrypted message

**Repository:** `vauth/salty-app`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2b8cb7f6653b` |
| Solution revision | `51ba2b6f53` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `5c8abdf321013bb829064d664102b717a4669150` |

**Notes before approving** (for you; not part of the pull request):

- Reviewer checklist: decrypt representative legacy ciphertext with its original key and verify the plaintext.
- Reviewer checklist: round-trip the new format and verify separate encryptions carry fresh salts.
- Reviewer checklist: verify tampered ciphertext and an incorrect key fail without returning plaintext.
- Reviewer checklist: decrypt valid legacy ciphertext whose IV starts with the new marker, and verify authentication failures return no plaintext.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 2b8cb7f6653b
```

Notes from the verdict after validation:

- settled by validation: The patched module must build and its unit tests must pass, including tests for new-format round trips and legacy ciphertext decryption.
- Reviewer checklist: decrypt representative legacy ciphertext with its original key and verify the plaintext.
- Reviewer checklist: round-trip the new format and verify separate encryptions carry fresh salts.
- Reviewer checklist: verify tampered ciphertext and an incorrect key fail without returning plaintext.
- Reviewer checklist: decrypt valid legacy ciphertext whose IV starts with the new marker, and verify authentication failures return no plaintext.

---

In `HashUtils.encode`, I found that the code encrypts the message with a key derived from the supplied salt and stores the IV and ciphertext as Base64. RVSec flagged the `Cipher.init` call because its key comes from a key specification that RVSec had already reported.

I changed key derivation to use a fresh random salt along with length-delimited user key and app salt values, and store that salt with a version marker, IV and ciphertext. Decoding supports the new layout and falls back to the legacy layout for short marker matches or authentication failures, preserving access to older data.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `BadPaddingException`

````kotlin
import javax.crypto.BadPaddingException
import javax.crypto.Cipher
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `RANDOM_SALT_LENGTH, VERSION_MARKER`

````kotlin
    private const val GCM_TAG_LENGTH_BITS = 128
    private const val RANDOM_SALT_LENGTH = 16
    private val VERSION_MARKER = byteArrayOf(0x53, 0x41, 0x4c, 0x54, 0x59, 0x01)
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `encode`

````kotlin
    fun encode(message: String, salt: String): String {
        try {
            val randomSalt = ByteArray(RANDOM_SALT_LENGTH)
            SecureRandom().nextBytes(randomSalt)
            val key = deriveKey(salt, randomSalt)
            
            val iv = ByteArray(GCM_IV_LENGTH)
            SecureRandom().nextBytes(iv)
            
            val cipher = Cipher.getInstance(ALGORITHM)
            cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
            
            val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
            val combined = VERSION_MARKER + randomSalt + iv + encryptedBytes
            return Base64.encodeToString(combined, Base64.NO_WRAP)
        } catch (e: Exception) {
            throw EncodingException("Failed to encode message: ${e.message}", e)
        }
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `decode`

````kotlin
    fun decode(encodedMessage: String, salt: String): String {
        try {
            val combined = Base64.decode(encodedMessage, Base64.NO_WRAP)
            
            if (combined.size <= GCM_IV_LENGTH) {
                throw DecodingException("Encoded message is too short")
            }

            val hasVersionMarker = combined.size >= VERSION_MARKER.size &&
                VERSION_MARKER.indices.all { combined[it] == VERSION_MARKER[it] }
            val minimumVersionedLength = VERSION_MARKER.size + RANDOM_SALT_LENGTH +
                GCM_IV_LENGTH + GCM_TAG_LENGTH_BITS / 8
            if (hasVersionMarker && combined.size >= minimumVersionedLength) {
                val saltEnd = VERSION_MARKER.size + RANDOM_SALT_LENGTH
                val randomSalt = combined.copyOfRange(VERSION_MARKER.size, saltEnd)
                val versionedIv = combined.copyOfRange(saltEnd, saltEnd + GCM_IV_LENGTH)
                val versionedCiphertext = combined.copyOfRange(saltEnd + GCM_IV_LENGTH, combined.size)
                val versionedKey = deriveKey(salt, randomSalt)
                val versionedCipher = Cipher.getInstance(ALGORITHM)
                versionedCipher.init(
                    Cipher.DECRYPT_MODE,
                    versionedKey,
                    GCMParameterSpec(GCM_TAG_LENGTH_BITS, versionedIv)
                )
                try {
                    val decryptedBytes = versionedCipher.doFinal(versionedCiphertext)
                    return String(decryptedBytes, StandardCharsets.UTF_8)
                } catch (e: BadPaddingException) {
                    // A legacy IV can begin with the version marker; try the complete legacy value.
                }
            }

            val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
            val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
            val key = deriveKey(salt)
            
            val cipher = Cipher.getInstance(ALGORITHM)
            cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
            val decryptedBytes = cipher.doFinal(encryptedBytes)
            
            return String(decryptedBytes, StandardCharsets.UTF_8)
            
        } catch (e: Exception) {
            throw DecodingException("Failed to decode message: ${e.message}", e)
        }
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `deriveKey, isValidEncodedMessage`

````kotlin
    private fun deriveKey(userKey: String, randomSalt: ByteArray): SecretKeySpec {
        val appSalt = BuildConfig.APP_SALT
        val password = "${userKey.length}:$userKey${appSalt.length}:$appSalt".toCharArray()
        val spec = PBEKeySpec(password, randomSalt, ITERATION_COUNT, KEY_LENGTH)
        try {
            val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
            val keyBytes = factory.generateSecret(spec).encoded
            return SecretKeySpec(keyBytes, KEY_ALGORITHM)
        } finally {
            spec.clearPassword()
            password.fill('\u0000')
        }
    }

    fun isValidEncodedMessage(encodedMessage: String): Boolean {
        return try {
            val decoded = Base64.decode(encodedMessage, Base64.NO_WRAP)
            decoded.size > GCM_IV_LENGTH
        } catch (e: Exception) {
            false
        }
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
index 55c4cbb..2b4e732 100644
--- a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
+++ b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
@@ -5,6 +5,7 @@ import com.vauth.salty.BuildConfig
 import java.nio.charset.StandardCharsets
 import java.security.MessageDigest
 import java.security.SecureRandom
+import javax.crypto.BadPaddingException
 import javax.crypto.Cipher
 import javax.crypto.SecretKeyFactory
 import javax.crypto.spec.GCMParameterSpec
@@ -19,10 +20,14 @@ object HashUtils {
     private const val KEY_LENGTH = 256
     private const val GCM_IV_LENGTH = 12
     private const val GCM_TAG_LENGTH_BITS = 128
+    private const val RANDOM_SALT_LENGTH = 16
+    private val VERSION_MARKER = byteArrayOf(0x53, 0x41, 0x4c, 0x54, 0x59, 0x01)
 
     fun encode(message: String, salt: String): String {
         try {
-            val key = deriveKey(salt)
+            val randomSalt = ByteArray(RANDOM_SALT_LENGTH)
+            SecureRandom().nextBytes(randomSalt)
+            val key = deriveKey(salt, randomSalt)
             
             val iv = ByteArray(GCM_IV_LENGTH)
             SecureRandom().nextBytes(iv)
@@ -31,7 +36,7 @@ object HashUtils {
             cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
             
             val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
-            val combined = iv + encryptedBytes
+            val combined = VERSION_MARKER + randomSalt + iv + encryptedBytes
             return Base64.encodeToString(combined, Base64.NO_WRAP)
         } catch (e: Exception) {
             throw EncodingException("Failed to encode message: ${e.message}", e)
@@ -46,6 +51,30 @@ object HashUtils {
                 throw DecodingException("Encoded message is too short")
             }
 
+            val hasVersionMarker = combined.size >= VERSION_MARKER.size &&
+                VERSION_MARKER.indices.all { combined[it] == VERSION_MARKER[it] }
+            val minimumVersionedLength = VERSION_MARKER.size + RANDOM_SALT_LENGTH +
+                GCM_IV_LENGTH + GCM_TAG_LENGTH_BITS / 8
+            if (hasVersionMarker && combined.size >= minimumVersionedLength) {
+                val saltEnd = VERSION_MARKER.size + RANDOM_SALT_LENGTH
+                val randomSalt = combined.copyOfRange(VERSION_MARKER.size, saltEnd)
+                val versionedIv = combined.copyOfRange(saltEnd, saltEnd + GCM_IV_LENGTH)
+                val versionedCiphertext = combined.copyOfRange(saltEnd + GCM_IV_LENGTH, combined.size)
+                val versionedKey = deriveKey(salt, randomSalt)
+                val versionedCipher = Cipher.getInstance(ALGORITHM)
+                versionedCipher.init(
+                    Cipher.DECRYPT_MODE,
+                    versionedKey,
+                    GCMParameterSpec(GCM_TAG_LENGTH_BITS, versionedIv)
+                )
+                try {
+                    val decryptedBytes = versionedCipher.doFinal(versionedCiphertext)
+                    return String(decryptedBytes, StandardCharsets.UTF_8)
+                } catch (e: BadPaddingException) {
+                    // A legacy IV can begin with the version marker; try the complete legacy value.
+                }
+            }
+
             val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
             val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
             val key = deriveKey(salt)
@@ -82,6 +111,20 @@ object HashUtils {
         return SecretKeySpec(keyBytes, KEY_ALGORITHM)
     }
     
+    private fun deriveKey(userKey: String, randomSalt: ByteArray): SecretKeySpec {
+        val appSalt = BuildConfig.APP_SALT
+        val password = "${userKey.length}:$userKey${appSalt.length}:$appSalt".toCharArray()
+        val spec = PBEKeySpec(password, randomSalt, ITERATION_COUNT, KEY_LENGTH)
+        try {
+            val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
+            val keyBytes = factory.generateSecret(spec).encoded
+            return SecretKeySpec(keyBytes, KEY_ALGORITHM)
+        } finally {
+            spec.clearPassword()
+            password.fill('\u0000')
+        }
+    }
+
     fun isValidEncodedMessage(encodedMessage: String): Boolean {
         return try {
             val decoded = Base64.decode(encodedMessage, Base64.NO_WRAP)
````
