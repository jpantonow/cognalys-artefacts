<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use a fresh salt to derive encryption keys

**Repository:** `vauth/salty-app`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2b8cb7f6653b` |
| Solution revision | `68c7e50ca5` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `bbbefbc61593f20cf600e392b295718b1477ddcd` |
| Draft rounds | `2 redrafts after a refusal and a new plan` |

**Read this draft first:** it stood only after 2 redrafts after a refusal and a new plan; the checks that refused this unit before passed it now, so read the diff closely before approving.

**Notes before approving** (for you; not part of the pull request):

- Reviewer checklist: verify legacy ciphertext fixtures decode, including inputs with Base64-ignored characters and format-discriminator edge cases.
- Reviewer checklist: verify new-format round trips and fresh KDF salts across encryptions, including a hyphen inserted within the marker.
- Reviewer checklist: verify wrong keys and tampered ciphertext are rejected.
- Reviewer checklist: verify PBEKeySpec password cleanup after successful and exceptional key derivation.
- Run the source-level recheck; stop publication if it rejects the retained legacy derivation.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 2b8cb7f6653b
```

Notes from the verdict after validation:

- settled by validation: Tests must verify legacy decoding and the new format, and the source-level recheck must decide whether the reported predicate is gone. Publication must stop if the retained legacy path causes that recheck to fail.
- Reviewer checklist: verify legacy ciphertext fixtures decode, including inputs with Base64-ignored characters and format-discriminator edge cases.
- Reviewer checklist: verify new-format round trips and fresh KDF salts across encryptions, including a hyphen inserted within the marker.
- Reviewer checklist: verify wrong keys and tampered ciphertext are rejected.
- Reviewer checklist: verify PBEKeySpec password cleanup after successful and exceptional key derivation.
- Run the source-level recheck; stop publication if it rejects the retained legacy derivation.

---

In `HashUtils.encode`, I encrypt the message with a key derived from the user-supplied key and `APP_SALT`. RVSec reports the `Cipher.init` call because its key comes from a `PBEKeySpec` already reported for constructing its salt from those inputs instead of random bytes.

I now generate a fresh 16-byte salt for each encryption and store it with the IV and ciphertext under a `=v2:` marker. This also resolves the non-random salt report in `deriveKey`, which `encode` calls. I updated decoding and validation to distinguish the layouts. The original `PBEKeySpec` remains in `deriveLegacyKey` when `decode` reads unmarked legacy ciphertext; RVSec still reports it whenever that legacy read runs.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `encode`

````kotlin
    fun encode(message: String, salt: String): String {
        try {
            val kdfSalt = ByteArray(16)
            SecureRandom().nextBytes(kdfSalt)
            val key = deriveKey(salt, kdfSalt)
            
            val iv = ByteArray(GCM_IV_LENGTH)
            SecureRandom().nextBytes(iv)
            
            val cipher = Cipher.getInstance(ALGORITHM)
            cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
            
            val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
            val combined = kdfSalt + iv + encryptedBytes
            return "=v2:" + Base64.encodeToString(combined, Base64.NO_WRAP)
        } catch (e: Exception) {
            throw EncodingException("Failed to encode message: ${e.message}", e)
        }
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `decode`

````kotlin
    fun decode(encodedMessage: String, salt: String): String {
        try {
            val payloadStart = findV2PayloadStart(encodedMessage)
            val combined = Base64.decode(
                if (payloadStart != null) encodedMessage.substring(payloadStart) else encodedMessage,
                Base64.NO_WRAP
            )
            val saltLength = if (payloadStart != null) 16 else 0
            
            if (combined.size < saltLength + GCM_IV_LENGTH + GCM_TAG_LENGTH_BITS / 8) {
                throw DecodingException("Encoded message is too short")
            }

            val iv = combined.copyOfRange(saltLength, saltLength + GCM_IV_LENGTH)
            val encryptedBytes = combined.copyOfRange(saltLength + GCM_IV_LENGTH, combined.size)
            val key = if (payloadStart != null) {
                deriveKey(salt, combined.copyOfRange(0, saltLength))
            } else {
                deriveLegacyKey(salt)
            }
            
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
    private fun deriveKey(userSalt: String, kdfSalt: ByteArray): SecretKeySpec {
        val appSalt = BuildConfig.APP_SALT
        val password = "${userSalt.length}:$userSalt${appSalt.length}:$appSalt".toCharArray()
        try {
            val spec = PBEKeySpec(password, kdfSalt, ITERATION_COUNT, KEY_LENGTH)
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

    private fun deriveLegacyKey(userSalt: String): SecretKeySpec {
        val appSalt = BuildConfig.APP_SALT.toByteArray(StandardCharsets.UTF_8)
        val combinedSalt = appSalt + userSalt.toByteArray(StandardCharsets.UTF_8)
        
        val spec = PBEKeySpec(
            userSalt.toCharArray(),
            combinedSalt,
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
    }

    private fun findV2PayloadStart(encodedMessage: String): Int? {
        var index = 0
        for (expected in "=v2:") {
            while (index < encodedMessage.length && encodedMessage[index] != expected) {
                val character = encodedMessage[index]
                if (character in 'A'..'Z' || character in 'a'..'z' ||
                    character in '0'..'9' || character == '+' || character == '/' || character == '=') {
                    return null
                }
                index++
            }
            if (index == encodedMessage.length) return null
            index++
        }
        return index
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `isValidEncodedMessage`

````kotlin
    fun isValidEncodedMessage(encodedMessage: String): Boolean {
        return try {
            val payloadStart = findV2PayloadStart(encodedMessage)
            val decoded = Base64.decode(
                if (payloadStart != null) encodedMessage.substring(payloadStart) else encodedMessage,
                Base64.NO_WRAP
            )
            val saltLength = if (payloadStart != null) 16 else 0
            decoded.size >= saltLength + GCM_IV_LENGTH + GCM_TAG_LENGTH_BITS / 8
        } catch (e: Exception) {
            false
        }
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
index 55c4cbb..abb5fed 100644
--- a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
+++ b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
@@ -22,7 +22,9 @@ object HashUtils {
 
     fun encode(message: String, salt: String): String {
         try {
-            val key = deriveKey(salt)
+            val kdfSalt = ByteArray(16)
+            SecureRandom().nextBytes(kdfSalt)
+            val key = deriveKey(salt, kdfSalt)
             
             val iv = ByteArray(GCM_IV_LENGTH)
             SecureRandom().nextBytes(iv)
@@ -31,8 +33,8 @@ object HashUtils {
             cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
             
             val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
-            val combined = iv + encryptedBytes
-            return Base64.encodeToString(combined, Base64.NO_WRAP)
+            val combined = kdfSalt + iv + encryptedBytes
+            return "=v2:" + Base64.encodeToString(combined, Base64.NO_WRAP)
         } catch (e: Exception) {
             throw EncodingException("Failed to encode message: ${e.message}", e)
         }
@@ -40,15 +42,24 @@ object HashUtils {
 
     fun decode(encodedMessage: String, salt: String): String {
         try {
-            val combined = Base64.decode(encodedMessage, Base64.NO_WRAP)
+            val payloadStart = findV2PayloadStart(encodedMessage)
+            val combined = Base64.decode(
+                if (payloadStart != null) encodedMessage.substring(payloadStart) else encodedMessage,
+                Base64.NO_WRAP
+            )
+            val saltLength = if (payloadStart != null) 16 else 0
             
-            if (combined.size <= GCM_IV_LENGTH) {
+            if (combined.size < saltLength + GCM_IV_LENGTH + GCM_TAG_LENGTH_BITS / 8) {
                 throw DecodingException("Encoded message is too short")
             }
 
-            val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
-            val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
-            val key = deriveKey(salt)
+            val iv = combined.copyOfRange(saltLength, saltLength + GCM_IV_LENGTH)
+            val encryptedBytes = combined.copyOfRange(saltLength + GCM_IV_LENGTH, combined.size)
+            val key = if (payloadStart != null) {
+                deriveKey(salt, combined.copyOfRange(0, saltLength))
+            } else {
+                deriveLegacyKey(salt)
+            }
             
             val cipher = Cipher.getInstance(ALGORITHM)
             cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
@@ -67,7 +78,24 @@ object HashUtils {
         return hashBytes.joinToString("") { "%02x".format(it) }
     }
     
-    private fun deriveKey(userSalt: String): SecretKeySpec {
+    private fun deriveKey(userSalt: String, kdfSalt: ByteArray): SecretKeySpec {
+        val appSalt = BuildConfig.APP_SALT
+        val password = "${userSalt.length}:$userSalt${appSalt.length}:$appSalt".toCharArray()
+        try {
+            val spec = PBEKeySpec(password, kdfSalt, ITERATION_COUNT, KEY_LENGTH)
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
+    }
+
+    private fun deriveLegacyKey(userSalt: String): SecretKeySpec {
         val appSalt = BuildConfig.APP_SALT.toByteArray(StandardCharsets.UTF_8)
         val combinedSalt = appSalt + userSalt.toByteArray(StandardCharsets.UTF_8)
         
@@ -77,15 +105,41 @@ object HashUtils {
             ITERATION_COUNT,
             KEY_LENGTH
         )
-        val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
-        val keyBytes = factory.generateSecret(spec).encoded
-        return SecretKeySpec(keyBytes, KEY_ALGORITHM)
+        try {
+            val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
+            val keyBytes = factory.generateSecret(spec).encoded
+            return SecretKeySpec(keyBytes, KEY_ALGORITHM)
+        } finally {
+            spec.clearPassword()
+        }
+    }
+
+    private fun findV2PayloadStart(encodedMessage: String): Int? {
+        var index = 0
+        for (expected in "=v2:") {
+            while (index < encodedMessage.length && encodedMessage[index] != expected) {
+                val character = encodedMessage[index]
+                if (character in 'A'..'Z' || character in 'a'..'z' ||
+                    character in '0'..'9' || character == '+' || character == '/' || character == '=') {
+                    return null
+                }
+                index++
+            }
+            if (index == encodedMessage.length) return null
+            index++
+        }
+        return index
     }
     
     fun isValidEncodedMessage(encodedMessage: String): Boolean {
         return try {
-            val decoded = Base64.decode(encodedMessage, Base64.NO_WRAP)
-            decoded.size > GCM_IV_LENGTH
+            val payloadStart = findV2PayloadStart(encodedMessage)
+            val decoded = Base64.decode(
+                if (payloadStart != null) encodedMessage.substring(payloadStart) else encodedMessage,
+                Base64.NO_WRAP
+            )
+            val saltLength = if (payloadStart != null) 16 else 0
+            decoded.size >= saltLength + GCM_IV_LENGTH + GCM_TAG_LENGTH_BITS / 8
         } catch (e: Exception) {
             false
         }
````
