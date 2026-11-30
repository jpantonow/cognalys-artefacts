<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use Android Keystore keys for new encryption

**Repository:** `vauth/salty-app`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2b8cb7f6653b` |
| Solution revision | `db52c6c045` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `baf0c1b56495a8cd0e6f7a19d4ddb2a65be26cf0` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 2b8cb7f6653b
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Affects `HashUtils.encode` in `app/src/main/java/com/vauth/salty/utils/HashUtils.kt`.

I found that new messages were encrypted with a PBKDF2-derived key passed directly to `Cipher.init`. During app execution, this broke the `CipherSpec` usage rule because the key had already been reported by the specification that produced it.

I changed new writes to use a versioned `v1:` AES/GCM envelope backed by an Android Keystore key, with the salt used as AAD. I retained decoding for unversioned legacy ciphertext and reject unsupported explicit versions, so existing stored messages remain readable while new messages use the current format.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils encryption constants`

````kotlin
    private const val ALGORITHM = "AES/GCM/NoPadding"
    private const val KEY_ALGORITHM = "AES"
    private const val SECRET_KEY_FACTORY_ALGORITHM = "PBKDF2WithHmacSHA256"
    private const val ITERATION_COUNT = 600000 
    private const val KEY_LENGTH = 256
    private const val GCM_IV_LENGTH = 12
    private const val GCM_TAG_LENGTH_BITS = 128
    private const val GCM_TAG_LENGTH_BYTES = GCM_TAG_LENGTH_BITS / 8
    private const val CURRENT_ENVELOPE_PREFIX = "v1:"
    private const val CURRENT_KEY_ALIAS = "com.vauth.salty.HashUtils.v1"
    private const val ANDROID_KEY_STORE = "AndroidKeyStore"
    private val VERSIONED_ENVELOPE_PREFIX = Regex("^v\\d+:")
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils.encode`

````kotlin
    enum class EncryptionFormat {
        CURRENT_GENERATED_KEY,
        LEGACY_PBKDF2
    }

    fun encode(message: String, salt: String): String {
        return encode(message, salt, EncryptionFormat.CURRENT_GENERATED_KEY)
    }

    fun encode(message: String, salt: String, format: EncryptionFormat): String {
        try {
            return when (format) {
                EncryptionFormat.CURRENT_GENERATED_KEY -> encodeCurrent(message, salt)
                EncryptionFormat.LEGACY_PBKDF2 -> encodeLegacy(message, salt)
            }
        } catch (e: EncodingException) {
            throw e
        } catch (e: Exception) {
            throw EncodingException("Failed to encode message: ${e.message}", e)
        }
    }

    private fun encodeCurrent(message: String, salt: String): String {
        val iv = ByteArray(GCM_IV_LENGTH)
        SecureRandom().nextBytes(iv)

        val cipher = Cipher.getInstance(ALGORITHM)
        cipher.init(Cipher.ENCRYPT_MODE, getCurrentEncryptionKey(), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
        cipher.updateAAD(salt.toByteArray(StandardCharsets.UTF_8))

        val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
        return CURRENT_ENVELOPE_PREFIX + Base64.encodeToString(iv + encryptedBytes, Base64.NO_WRAP)
    }

    private fun encodeLegacy(message: String, salt: String): String {
        val iv = ByteArray(GCM_IV_LENGTH)
        SecureRandom().nextBytes(iv)

        val cipher = Cipher.getInstance(ALGORITHM)
        cipher.init(Cipher.ENCRYPT_MODE, deriveKey(salt), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))

        val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
        return Base64.encodeToString(iv + encryptedBytes, Base64.NO_WRAP)
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils.decode`

````kotlin
    fun decode(encodedMessage: String, salt: String): String {
        try {
            return when {
                encodedMessage.startsWith(CURRENT_ENVELOPE_PREFIX) -> decodeCurrent(
                    encodedMessage.removePrefix(CURRENT_ENVELOPE_PREFIX),
                    salt
                )
                VERSIONED_ENVELOPE_PREFIX.containsMatchIn(encodedMessage) -> {
                    throw DecodingException("Unsupported encoded message version")
                }
                else -> decodeLegacy(encodedMessage, salt)
            }
        } catch (e: DecodingException) {
            throw e
        } catch (e: Exception) {
            throw DecodingException("Failed to decode message: ${e.message}", e)
        }
    }

    private fun decodeCurrent(encodedPayload: String, salt: String): String {
        val combined = Base64.decode(encodedPayload, Base64.NO_WRAP)
        validateCombinedCiphertext(combined)

        val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
        val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
        val cipher = Cipher.getInstance(ALGORITHM)
        cipher.init(Cipher.DECRYPT_MODE, getCurrentEncryptionKey(), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
        cipher.updateAAD(salt.toByteArray(StandardCharsets.UTF_8))
        return String(cipher.doFinal(encryptedBytes), StandardCharsets.UTF_8)
    }

    private fun decodeLegacy(encodedMessage: String, salt: String): String {
        val combined = Base64.decode(encodedMessage, Base64.NO_WRAP)
        validateCombinedCiphertext(combined)

        val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
        val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
        val cipher = Cipher.getInstance(ALGORITHM)
        cipher.init(Cipher.DECRYPT_MODE, deriveKey(salt), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
        return String(cipher.doFinal(encryptedBytes), StandardCharsets.UTF_8)
    }

    private fun validateCombinedCiphertext(combined: ByteArray) {
        if (combined.size < GCM_IV_LENGTH + GCM_TAG_LENGTH_BYTES) {
            throw DecodingException("Encoded message is too short")
        }
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils.deriveKey and HashUtils.getCurrentEncryptionKey`

````kotlin
    private fun deriveKey(userSalt: String): SecretKeySpec {
        val appSalt = BuildConfig.APP_SALT.toByteArray(StandardCharsets.UTF_8)
        val combinedSalt = appSalt + userSalt.toByteArray(StandardCharsets.UTF_8)
        val spec = PBEKeySpec(
            userSalt.toCharArray(),
            combinedSalt,
            ITERATION_COUNT,
            KEY_LENGTH
        )
        val keyBytes = try {
            SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM).generateSecret(spec).encoded
        } finally {
            spec.clearPassword()
        }
        return try {
            SecretKeySpec(keyBytes, KEY_ALGORITHM)
        } finally {
            keyBytes.fill(0)
        }
    }

    @Synchronized
    private fun getCurrentEncryptionKey(): javax.crypto.SecretKey {
        val keyStore = java.security.KeyStore.getInstance(ANDROID_KEY_STORE)
        keyStore.load(null)
        val existingKey = keyStore.getKey(CURRENT_KEY_ALIAS, null)
        if (existingKey != null) {
            return existingKey as? javax.crypto.SecretKey
                ?: throw IllegalStateException("Current encryption key is not an AES secret key")
        }

        val keyGenerator = javax.crypto.KeyGenerator.getInstance(
            android.security.keystore.KeyProperties.KEY_ALGORITHM_AES,
            ANDROID_KEY_STORE
        )
        val keySpec = android.security.keystore.KeyGenParameterSpec.Builder(
            CURRENT_KEY_ALIAS,
            android.security.keystore.KeyProperties.PURPOSE_ENCRYPT or
                android.security.keystore.KeyProperties.PURPOSE_DECRYPT
        )
            .setBlockModes(android.security.keystore.KeyProperties.BLOCK_MODE_GCM)
            .setEncryptionPaddings(android.security.keystore.KeyProperties.ENCRYPTION_PADDING_NONE)
            .setKeySize(KEY_LENGTH)
            .build()
        keyGenerator.init(keySpec)
        return keyGenerator.generateKey()
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils.isValidEncodedMessage`

````kotlin
    fun isValidEncodedMessage(encodedMessage: String): Boolean {
        return try {
            val payload = when {
                encodedMessage.startsWith(CURRENT_ENVELOPE_PREFIX) -> {
                    encodedMessage.removePrefix(CURRENT_ENVELOPE_PREFIX)
                }
                VERSIONED_ENVELOPE_PREFIX.containsMatchIn(encodedMessage) -> return false
                else -> encodedMessage
            }
            Base64.decode(payload, Base64.NO_WRAP).size >= GCM_IV_LENGTH + GCM_TAG_LENGTH_BYTES
        } catch (e: Exception) {
            false
        }
    }
````

#### `app/src/main/java/com/vauth/salty/SaltyViewModel.kt` — `SaltyViewModel.encodeMessage`

````kotlin
    /**
     * Encodes a message with the provided salt
     */
    fun encodeMessage(
        title: String,
        message: String,
        salt: String,
        notes: String = "",
        saveToHistory: Boolean = true
    ): OperationResult {
        return try {
            val encoded = HashUtils.encode(
                message,
                salt,
                HashUtils.EncryptionFormat.CURRENT_GENERATED_KEY
            )
            
            if (saveToHistory) {
                viewModelScope.launch {
                    val entry = MessageEntry(
                        title = title,
                        originalMessage = message,
                        encodedMessage = encoded,
                        salt = salt,
                        notes = notes,
                        messageType = MessageType.ENCODED
                    )
                    repository.insertMessage(entry)
                }
            }
            
            OperationResult.Success(encoded)
        } catch (e: EncodingException) {
            OperationResult.Error("Encoding failed: ${e.message}")
        } catch (e: Exception) {
            OperationResult.Error("Unexpected error: ${e.message}")
        }
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/vauth/salty/SaltyViewModel.kt b/app/src/main/java/com/vauth/salty/SaltyViewModel.kt
index ed157e9..58b8f61 100644
--- a/app/src/main/java/com/vauth/salty/SaltyViewModel.kt
+++ b/app/src/main/java/com/vauth/salty/SaltyViewModel.kt
@@ -95,7 +95,11 @@ class SaltyViewModel(application: Application) : AndroidViewModel(application) {
         saveToHistory: Boolean = true
     ): OperationResult {
         return try {
-            val encoded = HashUtils.encode(message, salt)
+            val encoded = HashUtils.encode(
+                message,
+                salt,
+                HashUtils.EncryptionFormat.CURRENT_GENERATED_KEY
+            )
             
             if (saveToHistory) {
                 viewModelScope.launch {
diff --git a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
index 55c4cbb..98d9bdd 100644
--- a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
+++ b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
@@ -19,47 +19,104 @@ object HashUtils {
     private const val KEY_LENGTH = 256
     private const val GCM_IV_LENGTH = 12
     private const val GCM_TAG_LENGTH_BITS = 128
+    private const val GCM_TAG_LENGTH_BYTES = GCM_TAG_LENGTH_BITS / 8
+    private const val CURRENT_ENVELOPE_PREFIX = "v1:"
+    private const val CURRENT_KEY_ALIAS = "com.vauth.salty.HashUtils.v1"
+    private const val ANDROID_KEY_STORE = "AndroidKeyStore"
+    private val VERSIONED_ENVELOPE_PREFIX = Regex("^v\\d+:")
+
+    enum class EncryptionFormat {
+        CURRENT_GENERATED_KEY,
+        LEGACY_PBKDF2
+    }
 
     fun encode(message: String, salt: String): String {
+        return encode(message, salt, EncryptionFormat.CURRENT_GENERATED_KEY)
+    }
+
+    fun encode(message: String, salt: String, format: EncryptionFormat): String {
         try {
-            val key = deriveKey(salt)
-            
-            val iv = ByteArray(GCM_IV_LENGTH)
-            SecureRandom().nextBytes(iv)
-            
-            val cipher = Cipher.getInstance(ALGORITHM)
-            cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
-            
-            val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
-            val combined = iv + encryptedBytes
-            return Base64.encodeToString(combined, Base64.NO_WRAP)
+            return when (format) {
+                EncryptionFormat.CURRENT_GENERATED_KEY -> encodeCurrent(message, salt)
+                EncryptionFormat.LEGACY_PBKDF2 -> encodeLegacy(message, salt)
+            }
+        } catch (e: EncodingException) {
+            throw e
         } catch (e: Exception) {
             throw EncodingException("Failed to encode message: ${e.message}", e)
         }
     }
 
+    private fun encodeCurrent(message: String, salt: String): String {
+        val iv = ByteArray(GCM_IV_LENGTH)
+        SecureRandom().nextBytes(iv)
+
+        val cipher = Cipher.getInstance(ALGORITHM)
+        cipher.init(Cipher.ENCRYPT_MODE, getCurrentEncryptionKey(), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
+        cipher.updateAAD(salt.toByteArray(StandardCharsets.UTF_8))
+
+        val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
+        return CURRENT_ENVELOPE_PREFIX + Base64.encodeToString(iv + encryptedBytes, Base64.NO_WRAP)
+    }
+
+    private fun encodeLegacy(message: String, salt: String): String {
+        val iv = ByteArray(GCM_IV_LENGTH)
+        SecureRandom().nextBytes(iv)
+
+        val cipher = Cipher.getInstance(ALGORITHM)
+        cipher.init(Cipher.ENCRYPT_MODE, deriveKey(salt), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
+
+        val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
+        return Base64.encodeToString(iv + encryptedBytes, Base64.NO_WRAP)
+    }
+
     fun decode(encodedMessage: String, salt: String): String {
         try {
-            val combined = Base64.decode(encodedMessage, Base64.NO_WRAP)
-            
-            if (combined.size <= GCM_IV_LENGTH) {
-                throw DecodingException("Encoded message is too short")
+            return when {
+                encodedMessage.startsWith(CURRENT_ENVELOPE_PREFIX) -> decodeCurrent(
+                    encodedMessage.removePrefix(CURRENT_ENVELOPE_PREFIX),
+                    salt
+                )
+                VERSIONED_ENVELOPE_PREFIX.containsMatchIn(encodedMessage) -> {
+                    throw DecodingException("Unsupported encoded message version")
+                }
+                else -> decodeLegacy(encodedMessage, salt)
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
+        } catch (e: DecodingException) {
+            throw e
         } catch (e: Exception) {
             throw DecodingException("Failed to decode message: ${e.message}", e)
         }
     }
+
+    private fun decodeCurrent(encodedPayload: String, salt: String): String {
+        val combined = Base64.decode(encodedPayload, Base64.NO_WRAP)
+        validateCombinedCiphertext(combined)
+
+        val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
+        val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
+        val cipher = Cipher.getInstance(ALGORITHM)
+        cipher.init(Cipher.DECRYPT_MODE, getCurrentEncryptionKey(), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
+        cipher.updateAAD(salt.toByteArray(StandardCharsets.UTF_8))
+        return String(cipher.doFinal(encryptedBytes), StandardCharsets.UTF_8)
+    }
+
+    private fun decodeLegacy(encodedMessage: String, salt: String): String {
+        val combined = Base64.decode(encodedMessage, Base64.NO_WRAP)
+        validateCombinedCiphertext(combined)
+
+        val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
+        val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
+        val cipher = Cipher.getInstance(ALGORITHM)
+        cipher.init(Cipher.DECRYPT_MODE, deriveKey(salt), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
+        return String(cipher.doFinal(encryptedBytes), StandardCharsets.UTF_8)
+    }
+
+    private fun validateCombinedCiphertext(combined: ByteArray) {
+        if (combined.size < GCM_IV_LENGTH + GCM_TAG_LENGTH_BYTES) {
+            throw DecodingException("Encoded message is too short")
+        }
+    }
     
     fun generateHash(message: String): String {
         val digest = MessageDigest.getInstance("SHA-256")
@@ -70,22 +127,61 @@ object HashUtils {
     private fun deriveKey(userSalt: String): SecretKeySpec {
         val appSalt = BuildConfig.APP_SALT.toByteArray(StandardCharsets.UTF_8)
         val combinedSalt = appSalt + userSalt.toByteArray(StandardCharsets.UTF_8)
-        
         val spec = PBEKeySpec(
             userSalt.toCharArray(),
             combinedSalt,
             ITERATION_COUNT,
             KEY_LENGTH
         )
-        val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
-        val keyBytes = factory.generateSecret(spec).encoded
-        return SecretKeySpec(keyBytes, KEY_ALGORITHM)
+        val keyBytes = try {
+            SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM).generateSecret(spec).encoded
+        } finally {
+            spec.clearPassword()
+        }
+        return try {
+            SecretKeySpec(keyBytes, KEY_ALGORITHM)
+        } finally {
+            keyBytes.fill(0)
+        }
+    }
+
+    @Synchronized
+    private fun getCurrentEncryptionKey(): javax.crypto.SecretKey {
+        val keyStore = java.security.KeyStore.getInstance(ANDROID_KEY_STORE)
+        keyStore.load(null)
+        val existingKey = keyStore.getKey(CURRENT_KEY_ALIAS, null)
+        if (existingKey != null) {
+            return existingKey as? javax.crypto.SecretKey
+                ?: throw IllegalStateException("Current encryption key is not an AES secret key")
+        }
+
+        val keyGenerator = javax.crypto.KeyGenerator.getInstance(
+            android.security.keystore.KeyProperties.KEY_ALGORITHM_AES,
+            ANDROID_KEY_STORE
+        )
+        val keySpec = android.security.keystore.KeyGenParameterSpec.Builder(
+            CURRENT_KEY_ALIAS,
+            android.security.keystore.KeyProperties.PURPOSE_ENCRYPT or
+                android.security.keystore.KeyProperties.PURPOSE_DECRYPT
+        )
+            .setBlockModes(android.security.keystore.KeyProperties.BLOCK_MODE_GCM)
+            .setEncryptionPaddings(android.security.keystore.KeyProperties.ENCRYPTION_PADDING_NONE)
+            .setKeySize(KEY_LENGTH)
+            .build()
+        keyGenerator.init(keySpec)
+        return keyGenerator.generateKey()
     }
     
     fun isValidEncodedMessage(encodedMessage: String): Boolean {
         return try {
-            val decoded = Base64.decode(encodedMessage, Base64.NO_WRAP)
-            decoded.size > GCM_IV_LENGTH
+            val payload = when {
+                encodedMessage.startsWith(CURRENT_ENVELOPE_PREFIX) -> {
+                    encodedMessage.removePrefix(CURRENT_ENVELOPE_PREFIX)
+                }
+                VERSIONED_ENVELOPE_PREFIX.containsMatchIn(encodedMessage) -> return false
+                else -> encodedMessage
+            }
+            Base64.decode(payload, Base64.NO_WRAP).size >= GCM_IV_LENGTH + GCM_TAG_LENGTH_BYTES
         } catch (e: Exception) {
             false
         }
````
