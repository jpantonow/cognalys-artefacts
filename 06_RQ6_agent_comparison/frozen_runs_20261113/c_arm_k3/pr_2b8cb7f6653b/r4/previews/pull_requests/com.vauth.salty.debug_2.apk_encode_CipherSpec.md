<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use a random salt when encrypting messages

**Repository:** `vauth/salty-app`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2b8cb7f6653b` |
| Solution revision | `7b3d054f32` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `ea1928342edff77ca225c82fc7d94f8b70486a41` |
| Draft rounds | `1 redraft after a refusal` |

**Read this draft first:** it stood only after 1 redraft after a refusal; the checks that refused this unit before passed it now, so read the diff closely before approving.

**Notes before approving** (for you; not part of the pull request):

- Reviewer checklist: verify new-format round trips, wrong-key rejection, and modified-ciphertext rejection.
- Reviewer checklist: verify legacy decryption, including an authenticated legacy ciphertext whose bytes resemble a structurally valid new-format envelope.
- Reviewer checklist: verify independently generated salts and PBEKeySpec password cleanup on successful and exceptional key generation.
- Reviewer checklist: run the module build, unit tests, androidTest compilation, and source-level predicate recheck; report any retained legacy-salt finding without suppressing it.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 2b8cb7f6653b
```

Notes from the verdict after validation:

- settled by validation: The deterministic source recheck must accept the patched files. The retained legacy-only derivation still uses the old deterministic salt, so the recheck may report it; do not suppress or conceal that result.
- Reviewer checklist: verify new-format round trips, wrong-key rejection, and modified-ciphertext rejection.
- Reviewer checklist: verify legacy decryption, including an authenticated legacy ciphertext whose bytes resemble a structurally valid new-format envelope.
- Reviewer checklist: verify independently generated salts and PBEKeySpec password cleanup on successful and exceptional key generation.
- Reviewer checklist: run the module build, unit tests, androidTest compilation, and source-level predicate recheck; report any retained legacy-salt finding without suppressing it.

---

`HashUtils.encode` encrypts the message with a key derived from the supplied salt and app salt. RVSec reports that the key passed to `Cipher.init` was already reported by the specification that produced it.

I changed encryption to use a fresh random salt and store it with the IV and ciphertext in a versioned envelope. The decoder tries the original layout and derivation if the new envelope cannot be used, and key derivation clears password material even on failure. Data written by this version is not readable by earlier versions of the app.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `FORMAT_MARKER, SALT_LENGTH`

````kotlin
    private const val GCM_IV_LENGTH = 12
    private const val GCM_TAG_LENGTH_BITS = 128
    private const val FORMAT_MARKER = "SALTY:v1:"
    private const val SALT_LENGTH = 16
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `encode`

````kotlin
    fun encode(message: String, salt: String): String {
        try {
            val random = SecureRandom()
            val randomSalt = ByteArray(SALT_LENGTH)
            random.nextBytes(randomSalt)
            val key = deriveKey(salt, randomSalt, legacy = false)
            
            val iv = ByteArray(GCM_IV_LENGTH)
            random.nextBytes(iv)
            
            val cipher = Cipher.getInstance(ALGORITHM)
            cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
            
            val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
            val combined = FORMAT_MARKER.toByteArray(StandardCharsets.US_ASCII) + randomSalt + iv + encryptedBytes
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

            val marker = FORMAT_MARKER.toByteArray(StandardCharsets.US_ASCII)
            val minimumEnvelopeLength = marker.size + SALT_LENGTH + GCM_IV_LENGTH + GCM_TAG_LENGTH_BITS / 8
            if (combined.size >= minimumEnvelopeLength &&
                combined.copyOfRange(0, marker.size).contentEquals(marker)
            ) {
                try {
                    val saltEnd = marker.size + SALT_LENGTH
                    val ivEnd = saltEnd + GCM_IV_LENGTH
                    val randomSalt = combined.copyOfRange(marker.size, saltEnd)
                    val iv = combined.copyOfRange(saltEnd, ivEnd)
                    val encryptedBytes = combined.copyOfRange(ivEnd, combined.size)
                    val key = deriveKey(salt, randomSalt, legacy = false)
                    val cipher = Cipher.getInstance(ALGORITHM)
                    cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
                    val decryptedBytes = cipher.doFinal(encryptedBytes)
                    return String(decryptedBytes, StandardCharsets.UTF_8)
                } catch (_: Exception) {
                    // A legacy IV can begin with the version marker.
                }
            }

            val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
            val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
            val appSalt = BuildConfig.APP_SALT.toByteArray(StandardCharsets.UTF_8)
            val legacySalt = appSalt + salt.toByteArray(StandardCharsets.UTF_8)
            val key = deriveKey(salt, legacySalt, legacy = true)
            
            val cipher = Cipher.getInstance(ALGORITHM)
            cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
            val decryptedBytes = cipher.doFinal(encryptedBytes)
            
            return String(decryptedBytes, StandardCharsets.UTF_8)
            
        } catch (e: Exception) {
            throw DecodingException("Failed to decode message: ${e.message}", e)
        }
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `deriveKey`

````kotlin
    private fun deriveKey(userSalt: String, selectedSalt: ByteArray, legacy: Boolean): SecretKeySpec {
        val password = if (legacy) {
            userSalt.toCharArray()
        } else {
            "${userSalt.length}:$userSalt${BuildConfig.APP_SALT}".toCharArray()
        }
        
        try {
            val spec = PBEKeySpec(
                password,
                selectedSalt,
                ITERATION_COUNT,
                KEY_LENGTH
            )
            try {
                val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
                val keyBytes = factory.generateSecret(spec).encoded
                return SecretKeySpec(keyBytes, KEY_ALGORITHM)
            } finally {
                spec.clearPassword()
            }
        } finally {
            password.fill('\u0000')
        }
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
index 55c4cbb..c7be235 100644
--- a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
+++ b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
@@ -19,19 +19,24 @@ object HashUtils {
     private const val KEY_LENGTH = 256
     private const val GCM_IV_LENGTH = 12
     private const val GCM_TAG_LENGTH_BITS = 128
+    private const val FORMAT_MARKER = "SALTY:v1:"
+    private const val SALT_LENGTH = 16
 
     fun encode(message: String, salt: String): String {
         try {
-            val key = deriveKey(salt)
+            val random = SecureRandom()
+            val randomSalt = ByteArray(SALT_LENGTH)
+            random.nextBytes(randomSalt)
+            val key = deriveKey(salt, randomSalt, legacy = false)
             
             val iv = ByteArray(GCM_IV_LENGTH)
-            SecureRandom().nextBytes(iv)
+            random.nextBytes(iv)
             
             val cipher = Cipher.getInstance(ALGORITHM)
             cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
             
             val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
-            val combined = iv + encryptedBytes
+            val combined = FORMAT_MARKER.toByteArray(StandardCharsets.US_ASCII) + randomSalt + iv + encryptedBytes
             return Base64.encodeToString(combined, Base64.NO_WRAP)
         } catch (e: Exception) {
             throw EncodingException("Failed to encode message: ${e.message}", e)
@@ -46,9 +51,32 @@ object HashUtils {
                 throw DecodingException("Encoded message is too short")
             }
 
+            val marker = FORMAT_MARKER.toByteArray(StandardCharsets.US_ASCII)
+            val minimumEnvelopeLength = marker.size + SALT_LENGTH + GCM_IV_LENGTH + GCM_TAG_LENGTH_BITS / 8
+            if (combined.size >= minimumEnvelopeLength &&
+                combined.copyOfRange(0, marker.size).contentEquals(marker)
+            ) {
+                try {
+                    val saltEnd = marker.size + SALT_LENGTH
+                    val ivEnd = saltEnd + GCM_IV_LENGTH
+                    val randomSalt = combined.copyOfRange(marker.size, saltEnd)
+                    val iv = combined.copyOfRange(saltEnd, ivEnd)
+                    val encryptedBytes = combined.copyOfRange(ivEnd, combined.size)
+                    val key = deriveKey(salt, randomSalt, legacy = false)
+                    val cipher = Cipher.getInstance(ALGORITHM)
+                    cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
+                    val decryptedBytes = cipher.doFinal(encryptedBytes)
+                    return String(decryptedBytes, StandardCharsets.UTF_8)
+                } catch (_: Exception) {
+                    // A legacy IV can begin with the version marker.
+                }
+            }
+
             val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
             val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
-            val key = deriveKey(salt)
+            val appSalt = BuildConfig.APP_SALT.toByteArray(StandardCharsets.UTF_8)
+            val legacySalt = appSalt + salt.toByteArray(StandardCharsets.UTF_8)
+            val key = deriveKey(salt, legacySalt, legacy = true)
             
             val cipher = Cipher.getInstance(ALGORITHM)
             cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
@@ -67,19 +95,30 @@ object HashUtils {
         return hashBytes.joinToString("") { "%02x".format(it) }
     }
     
-    private fun deriveKey(userSalt: String): SecretKeySpec {
-        val appSalt = BuildConfig.APP_SALT.toByteArray(StandardCharsets.UTF_8)
-        val combinedSalt = appSalt + userSalt.toByteArray(StandardCharsets.UTF_8)
+    private fun deriveKey(userSalt: String, selectedSalt: ByteArray, legacy: Boolean): SecretKeySpec {
+        val password = if (legacy) {
+            userSalt.toCharArray()
+        } else {
+            "${userSalt.length}:$userSalt${BuildConfig.APP_SALT}".toCharArray()
+        }
         
-        val spec = PBEKeySpec(
-            userSalt.toCharArray(),
-            combinedSalt,
-            ITERATION_COUNT,
-            KEY_LENGTH
-        )
-        val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
-        val keyBytes = factory.generateSecret(spec).encoded
-        return SecretKeySpec(keyBytes, KEY_ALGORITHM)
+        try {
+            val spec = PBEKeySpec(
+                password,
+                selectedSalt,
+                ITERATION_COUNT,
+                KEY_LENGTH
+            )
+            try {
+                val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
+                val keyBytes = factory.generateSecret(spec).encoded
+                return SecretKeySpec(keyBytes, KEY_ALGORITHM)
+            } finally {
+                spec.clearPassword()
+            }
+        } finally {
+            password.fill('\u0000')
+        }
     }
     
     fun isValidEncodedMessage(encodedMessage: String): Boolean {
````
