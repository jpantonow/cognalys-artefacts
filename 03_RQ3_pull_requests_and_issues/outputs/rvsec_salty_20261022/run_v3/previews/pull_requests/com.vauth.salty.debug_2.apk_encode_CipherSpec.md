<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Generate PBKDF2 salts for new encrypted values

**Repository:** `vauth/salty-app`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2b8cb7f6653b` |
| Solution revision | `4b0aa8823c` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `1803f27d14f2ac7c0fb4ca2ec19491d806d9a9db` |

**Notes before approving** (for you; not part of the pull request):

- Reviewer validation checklist (no repository test source set exists, so no test-file edit can be generated): add and run a test that encrypts the same message twice with the same user key, confirms the serialized current-format KDF salts differ, and confirms both values decrypt successfully.
- Reviewer validation checklist: add and run a compatibility test using a fixture produced by the prior Base64(IV || ciphertext) representation and prior PBKDF2 derivation; the patched decoder must decrypt it with the supplied user key.
- Reviewer validation checklist: add and run tests that decrypt a newly written versioned envelope and reject malformed, truncated, and unsupported-version current-format envelopes without attempting legacy decoding.
- Reviewer validation checklist: add and run an altered-ciphertext/tag test to confirm the existing AES-GCM authentication-failure behavior remains intact.
- Run the patched module build, unit tests when a test source set is available, Android-test source compilation, and the deterministic source-level recheck that the joined PBEKeySpec randomized-source predicate and echoed Cipher key predicate are absent from the patched file.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 2b8cb7f6653b
```

Notes from the verdict after validation:

- Reviewer validation checklist (no repository test source set exists, so no test-file edit can be generated): add and run a test that encrypts the same message twice with the same user key, confirms the serialized current-format KDF salts differ, and confirms both values decrypt successfully.
- Reviewer validation checklist: add and run a compatibility test using a fixture produced by the prior Base64(IV || ciphertext) representation and prior PBKDF2 derivation; the patched decoder must decrypt it with the supplied user key.
- Reviewer validation checklist: add and run tests that decrypt a newly written versioned envelope and reject malformed, truncated, and unsupported-version current-format envelopes without attempting legacy decoding.
- Reviewer validation checklist: add and run an altered-ciphertext/tag test to confirm the existing AES-GCM authentication-failure behavior remains intact.
- Run the patched module build, unit tests when a test source set is available, Android-test source compilation, and the deterministic source-level recheck that the joined PBEKeySpec randomized-source predicate and echoed Cipher key predicate are absent from the patched file.

---

I found that `HashUtils.encode` derives its AES key from the caller-provided salt while generating only a random IV and storing the IV with ciphertext. This breaks the analysis tool’s usage rule because the PBKDF2 salt used for key derivation must come from a randomized source. The same change also resolves this rule issue in `deriveKey`.

I now generate a fresh PBKDF2 salt for every new encryption and store it with the IV and ciphertext in an unambiguous versioned envelope. `decode` selects the derivation from that envelope, rejects marked malformed or unsupported envelopes, and retains legacy decoding for persisted IV-prefixed ciphertext. This is safe because current and legacy formats are distinguished before decoding.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils`

````kotlin
object HashUtils {
    private const val ALGORITHM = "AES/GCM/NoPadding"
    private const val KEY_ALGORITHM = "AES"
    private const val SECRET_KEY_FACTORY_ALGORITHM = "PBKDF2WithHmacSHA256"
    private const val ITERATION_COUNT = 600000 
    private const val KEY_LENGTH = 256
    private const val KDF_SALT_LENGTH = 16
    private const val GCM_IV_LENGTH = 12
    private const val GCM_TAG_LENGTH_BITS = 128
    private const val GCM_TAG_LENGTH_BYTES = GCM_TAG_LENGTH_BITS / 8
    private const val CURRENT_ENVELOPE_PREFIX = "salty:"
    private const val CURRENT_ENVELOPE_VERSION = "1"
    private const val ENVELOPE_DELIMITER = ':'

    fun encode(message: String, salt: String): String {
        try {
            val kdfSalt = ByteArray(KDF_SALT_LENGTH)
            val iv = ByteArray(GCM_IV_LENGTH)
            SecureRandom().apply {
                nextBytes(kdfSalt)
                nextBytes(iv)
            }
            
            val key = deriveCurrentKey(salt, kdfSalt)
            val cipher = Cipher.getInstance(ALGORITHM)
            cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
            
            val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
            return listOf(
                CURRENT_ENVELOPE_PREFIX.dropLast(1),
                CURRENT_ENVELOPE_VERSION,
                Base64.encodeToString(kdfSalt, Base64.NO_WRAP),
                Base64.encodeToString(iv, Base64.NO_WRAP),
                Base64.encodeToString(encryptedBytes, Base64.NO_WRAP)
            ).joinToString(ENVELOPE_DELIMITER.toString())
        } catch (e: Exception) {
            throw EncodingException("Failed to encode message: ${e.message}", e)
        }
    }

    fun decode(encodedMessage: String, salt: String): String {
        try {
            return if (encodedMessage.startsWith(CURRENT_ENVELOPE_PREFIX)) {
                decodeCurrentEnvelope(encodedMessage, salt)
            } else {
                decodeLegacyEnvelope(encodedMessage, salt)
            }
        } catch (e: Exception) {
            throw DecodingException("Failed to decode message: ${e.message}", e)
        }
    }
    
    fun generateHash(message: String): String {
        val digest = MessageDigest.getInstance("SHA-256")
        val hashBytes = digest.digest(message.toByteArray(StandardCharsets.UTF_8))
        return hashBytes.joinToString("") { "%02x".format(it) }
    }
    
    private fun decodeCurrentEnvelope(encodedMessage: String, userSalt: String): String {
        val envelope = parseCurrentEnvelope(encodedMessage)
        val key = deriveCurrentKey(userSalt, envelope.kdfSalt)
        return decrypt(envelope.encryptedBytes, key, envelope.iv)
    }

    private fun decodeLegacyEnvelope(encodedMessage: String, userSalt: String): String {
        val combined = Base64.decode(encodedMessage, Base64.NO_WRAP)
        if (combined.size <= GCM_IV_LENGTH) {
            throw DecodingException("Encoded message is too short")
        }

        val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
        val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
        return decrypt(encryptedBytes, deriveLegacyKey(userSalt), iv)
    }

    private fun decrypt(encryptedBytes: ByteArray, key: SecretKeySpec, iv: ByteArray): String {
        val cipher = Cipher.getInstance(ALGORITHM)
        cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
        val decryptedBytes = cipher.doFinal(encryptedBytes)
        return String(decryptedBytes, StandardCharsets.UTF_8)
    }

    private fun parseCurrentEnvelope(encodedMessage: String): CurrentEnvelope {
        val parts = encodedMessage.split(ENVELOPE_DELIMITER)
        if (parts.size != 5 ||
            parts[0] != CURRENT_ENVELOPE_PREFIX.dropLast(1) ||
            parts[1] != CURRENT_ENVELOPE_VERSION ||
            parts[2].isEmpty() ||
            parts[3].isEmpty() ||
            parts[4].isEmpty()
        ) {
            throw DecodingException("Malformed or unsupported current encoded message")
        }

        val kdfSalt = Base64.decode(parts[2], Base64.NO_WRAP)
        val iv = Base64.decode(parts[3], Base64.NO_WRAP)
        val encryptedBytes = Base64.decode(parts[4], Base64.NO_WRAP)
        if (kdfSalt.size != KDF_SALT_LENGTH ||
            iv.size != GCM_IV_LENGTH ||
            encryptedBytes.size < GCM_TAG_LENGTH_BYTES
        ) {
            throw DecodingException("Malformed current encoded message")
        }

        return CurrentEnvelope(kdfSalt, iv, encryptedBytes)
    }

    private fun deriveCurrentKey(userSalt: String, kdfSalt: ByteArray): SecretKeySpec {
        val password = (userSalt + '\u0000' + BuildConfig.APP_SALT).toCharArray()
        return deriveKey(password, kdfSalt)
    }

    private fun deriveLegacyKey(userSalt: String): SecretKeySpec {
        val appSalt = BuildConfig.APP_SALT.toByteArray(StandardCharsets.UTF_8)
        val legacyKdfSalt = appSalt + userSalt.toByteArray(StandardCharsets.UTF_8)
        return deriveKey(userSalt.toCharArray(), legacyKdfSalt)
    }
        
    private fun deriveKey(password: CharArray, kdfSalt: ByteArray): SecretKeySpec {
        val spec = PBEKeySpec(password, kdfSalt, ITERATION_COUNT, KEY_LENGTH)
        return try {
            val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
            val keyBytes = factory.generateSecret(spec).encoded
            try {
                SecretKeySpec(keyBytes, KEY_ALGORITHM)
            } finally {
                keyBytes.fill(0)
            }
        } finally {
            spec.clearPassword()
            password.fill('\u0000')
        }
    }
    
    fun isValidEncodedMessage(encodedMessage: String): Boolean {
        return try {
            if (encodedMessage.startsWith(CURRENT_ENVELOPE_PREFIX)) {
                parseCurrentEnvelope(encodedMessage)
                true
            } else {
                Base64.decode(encodedMessage, Base64.NO_WRAP).size > GCM_IV_LENGTH
            }
        } catch (e: Exception) {
            false
        }
    }

    private data class CurrentEnvelope(
        val kdfSalt: ByteArray,
        val iv: ByteArray,
        val encryptedBytes: ByteArray
    )
}
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
index 55c4cbb..9959d12 100644
--- a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
+++ b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
@@ -17,22 +17,35 @@ object HashUtils {
     private const val SECRET_KEY_FACTORY_ALGORITHM = "PBKDF2WithHmacSHA256"
     private const val ITERATION_COUNT = 600000 
     private const val KEY_LENGTH = 256
+    private const val KDF_SALT_LENGTH = 16
     private const val GCM_IV_LENGTH = 12
     private const val GCM_TAG_LENGTH_BITS = 128
+    private const val GCM_TAG_LENGTH_BYTES = GCM_TAG_LENGTH_BITS / 8
+    private const val CURRENT_ENVELOPE_PREFIX = "salty:"
+    private const val CURRENT_ENVELOPE_VERSION = "1"
+    private const val ENVELOPE_DELIMITER = ':'
 
     fun encode(message: String, salt: String): String {
         try {
-            val key = deriveKey(salt)
-            
+            val kdfSalt = ByteArray(KDF_SALT_LENGTH)
             val iv = ByteArray(GCM_IV_LENGTH)
-            SecureRandom().nextBytes(iv)
+            SecureRandom().apply {
+                nextBytes(kdfSalt)
+                nextBytes(iv)
+            }
             
+            val key = deriveCurrentKey(salt, kdfSalt)
             val cipher = Cipher.getInstance(ALGORITHM)
             cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
             
             val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
-            val combined = iv + encryptedBytes
-            return Base64.encodeToString(combined, Base64.NO_WRAP)
+            return listOf(
+                CURRENT_ENVELOPE_PREFIX.dropLast(1),
+                CURRENT_ENVELOPE_VERSION,
+                Base64.encodeToString(kdfSalt, Base64.NO_WRAP),
+                Base64.encodeToString(iv, Base64.NO_WRAP),
+                Base64.encodeToString(encryptedBytes, Base64.NO_WRAP)
+            ).joinToString(ENVELOPE_DELIMITER.toString())
         } catch (e: Exception) {
             throw EncodingException("Failed to encode message: ${e.message}", e)
         }
@@ -40,22 +53,11 @@ object HashUtils {
 
     fun decode(encodedMessage: String, salt: String): String {
         try {
-            val combined = Base64.decode(encodedMessage, Base64.NO_WRAP)
-            
-            if (combined.size <= GCM_IV_LENGTH) {
-                throw DecodingException("Encoded message is too short")
+            return if (encodedMessage.startsWith(CURRENT_ENVELOPE_PREFIX)) {
+                decodeCurrentEnvelope(encodedMessage, salt)
+            } else {
+                decodeLegacyEnvelope(encodedMessage, salt)
             }
-
-            val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
-            val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
-            val key = deriveKey(salt)
-            
-            val cipher = Cipher.getInstance(ALGORITHM)
-            cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
-            val decryptedBytes = cipher.doFinal(encryptedBytes)
-            
-            return String(decryptedBytes, StandardCharsets.UTF_8)
-            
         } catch (e: Exception) {
             throw DecodingException("Failed to decode message: ${e.message}", e)
         }
@@ -67,29 +69,100 @@ object HashUtils {
         return hashBytes.joinToString("") { "%02x".format(it) }
     }
     
-    private fun deriveKey(userSalt: String): SecretKeySpec {
+    private fun decodeCurrentEnvelope(encodedMessage: String, userSalt: String): String {
+        val envelope = parseCurrentEnvelope(encodedMessage)
+        val key = deriveCurrentKey(userSalt, envelope.kdfSalt)
+        return decrypt(envelope.encryptedBytes, key, envelope.iv)
+    }
+
+    private fun decodeLegacyEnvelope(encodedMessage: String, userSalt: String): String {
+        val combined = Base64.decode(encodedMessage, Base64.NO_WRAP)
+        if (combined.size <= GCM_IV_LENGTH) {
+            throw DecodingException("Encoded message is too short")
+        }
+
+        val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
+        val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
+        return decrypt(encryptedBytes, deriveLegacyKey(userSalt), iv)
+    }
+
+    private fun decrypt(encryptedBytes: ByteArray, key: SecretKeySpec, iv: ByteArray): String {
+        val cipher = Cipher.getInstance(ALGORITHM)
+        cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
+        val decryptedBytes = cipher.doFinal(encryptedBytes)
+        return String(decryptedBytes, StandardCharsets.UTF_8)
+    }
+
+    private fun parseCurrentEnvelope(encodedMessage: String): CurrentEnvelope {
+        val parts = encodedMessage.split(ENVELOPE_DELIMITER)
+        if (parts.size != 5 ||
+            parts[0] != CURRENT_ENVELOPE_PREFIX.dropLast(1) ||
+            parts[1] != CURRENT_ENVELOPE_VERSION ||
+            parts[2].isEmpty() ||
+            parts[3].isEmpty() ||
+            parts[4].isEmpty()
+        ) {
+            throw DecodingException("Malformed or unsupported current encoded message")
+        }
+
+        val kdfSalt = Base64.decode(parts[2], Base64.NO_WRAP)
+        val iv = Base64.decode(parts[3], Base64.NO_WRAP)
+        val encryptedBytes = Base64.decode(parts[4], Base64.NO_WRAP)
+        if (kdfSalt.size != KDF_SALT_LENGTH ||
+            iv.size != GCM_IV_LENGTH ||
+            encryptedBytes.size < GCM_TAG_LENGTH_BYTES
+        ) {
+            throw DecodingException("Malformed current encoded message")
+        }
+
+        return CurrentEnvelope(kdfSalt, iv, encryptedBytes)
+    }
+
+    private fun deriveCurrentKey(userSalt: String, kdfSalt: ByteArray): SecretKeySpec {
+        val password = (userSalt + '\u0000' + BuildConfig.APP_SALT).toCharArray()
+        return deriveKey(password, kdfSalt)
+    }
+
+    private fun deriveLegacyKey(userSalt: String): SecretKeySpec {
         val appSalt = BuildConfig.APP_SALT.toByteArray(StandardCharsets.UTF_8)
-        val combinedSalt = appSalt + userSalt.toByteArray(StandardCharsets.UTF_8)
+        val legacyKdfSalt = appSalt + userSalt.toByteArray(StandardCharsets.UTF_8)
+        return deriveKey(userSalt.toCharArray(), legacyKdfSalt)
+    }
         
-        val spec = PBEKeySpec(
-            userSalt.toCharArray(),
-            combinedSalt,
-            ITERATION_COUNT,
-            KEY_LENGTH
-        )
-        val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
-        val keyBytes = factory.generateSecret(spec).encoded
-        return SecretKeySpec(keyBytes, KEY_ALGORITHM)
+    private fun deriveKey(password: CharArray, kdfSalt: ByteArray): SecretKeySpec {
+        val spec = PBEKeySpec(password, kdfSalt, ITERATION_COUNT, KEY_LENGTH)
+        return try {
+            val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
+            val keyBytes = factory.generateSecret(spec).encoded
+            try {
+                SecretKeySpec(keyBytes, KEY_ALGORITHM)
+            } finally {
+                keyBytes.fill(0)
+            }
+        } finally {
+            spec.clearPassword()
+            password.fill('\u0000')
+        }
     }
     
     fun isValidEncodedMessage(encodedMessage: String): Boolean {
         return try {
-            val decoded = Base64.decode(encodedMessage, Base64.NO_WRAP)
-            decoded.size > GCM_IV_LENGTH
+            if (encodedMessage.startsWith(CURRENT_ENVELOPE_PREFIX)) {
+                parseCurrentEnvelope(encodedMessage)
+                true
+            } else {
+                Base64.decode(encodedMessage, Base64.NO_WRAP).size > GCM_IV_LENGTH
+            }
         } catch (e: Exception) {
             false
         }
     }
+
+    private data class CurrentEnvelope(
+        val kdfSalt: ByteArray,
+        val iv: ByteArray,
+        val encryptedBytes: ByteArray
+    )
 }
 
 class EncodingException(message: String, cause: Throwable? = null) : Exception(message, cause)
````
