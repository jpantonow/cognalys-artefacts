<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use per-record PBE salts for versioned ciphertext

**Repository:** `vauth/salty-app`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2b8cb7f6653b` |
| Solution revision | `a47918f093` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success_app_module_only` |
| Commit | `2be6a6ef4af1a836de285025a9fde72f54eae03c` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: Approve whether v1 records may use the caller-provided salt solely as the PBKDF2 password together with the generated, envelope-carried PBE salt, rather than continuing to incorporate BuildConfig.APP_SALT into the PBKDF2 salt. The patch preserves caller-salt key binding and legacy compatibility, but this new-record derivation semantic is not settled by the supplied policy.
- compatibility_contract: A Gradle build, unit tests, androidTest compilation, and source recheck cannot establish compatibility with persisted or external salt-value contracts.
- runtime_behavior: The available pipeline does not execute instrumentation tests on a device or confirm the deployed provider behavior.
- maintainer_decision: No supplied policy authorizes changing the salt ownership or caller contract.
- A maintainer must approve the new-record treatment of the caller-provided salt: the versioned format retains it as required key-binding input while the PBEKeySpec salt becomes independently generated per-record material. This must not silently discard caller-visible salt semantics. [CLM-006, CLM-007]
- Confirm from the installed PBEKeySpec, SecretKeyFactory, SecretKeySpec, and CipherSpec producer rules and the resulting analysis trace that the new SecureRandom-originated per-record PBE salt causes the derived AES SecretKeySpec passed to Cipher.init to satisfy both the joint PBEKeySpec finding and CipherSpec's generated-key requirement. [CLM-001, CLM-005, CLM-006]
- Review external consumers of HashUtils ciphertext before publication. New ciphertext is intentionally version-prefixed and self-contained; legacy unprefixed ciphertext must remain decoded with the historical caller-provided salt. [CLM-004, CLM-006, CLM-007]
- Confirm on the deployed Android JCA provider that the new-record derivation and AES/GCM/NoPadding encryption/decryption round-trip with the existing 128-bit GCM parameters. [CLM-001, CLM-002]
- Reviewer checklist (no repository test source set exists, so no test-file edit can be planned): verify a newly encoded value round-trips through the existing direct encodeMessage/decodeMessage interface using the same caller-provided salt.
- Reviewer checklist (no repository test source set exists): verify pre-change, unprefixed ciphertext still decrypts with its historical caller-provided salt.
- Reviewer checklist (no repository test source set exists): verify independently encoded new records contain distinct generated PBE-salt material and both decrypt without querying MessageEntry history.
- Reviewer checklist: run the module Gradle build, available unit-test task, androidTest-source compilation, and deterministic source recheck for CipherSpec and PBEKeySpecSpec.
- Reviewer checklist: run an Android-device/provider AES/GCM/NoPadding round-trip using the changed versioned key-derivation path.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 2b8cb7f6653b
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Today, `encode` derives the key passed to `Cipher.init` from the existing salt path. CipherSpec reported that key, and `deriveKey` also passed a second `PBEKeySpec` argument that was not observed to come from a randomized source. This violates CipherSpec's usage rule.

I generate and store a fresh PBE salt in a `v1:` ciphertext envelope alongside the IV and ciphertext, then use it during decryption. I retain the unprefixed envelope and legacy derivation path for existing records, and update validation to recognize both formats. This also resolves the same rule violation in `deriveKey`. This change uses the caller-provided salt as the PBKDF2 password with a generated, envelope-carried PBE salt for v1 records, rather than continuing to incorporate `BuildConfig.APP_SALT` into the PBKDF2 salt.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The changed module builds with this change (`:app:compileDebugSources`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils.GCM_IV_LENGTH`

````kotlin
    private const val GCM_IV_LENGTH = 12
    private const val PBE_SALT_LENGTH = 16
    private const val CIPHERTEXT_VERSION_PREFIX = "v1:"
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils.encode`

````kotlin
    fun encode(message: String, salt: String): String {
        try {
            val pbeSalt = ByteArray(PBE_SALT_LENGTH)
            SecureRandom().nextBytes(pbeSalt)
            val key = deriveKey(salt, pbeSalt)
            
            val iv = ByteArray(GCM_IV_LENGTH)
            SecureRandom().nextBytes(iv)
            
            val cipher = Cipher.getInstance(ALGORITHM)
            cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
            
            val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
            val combined = pbeSalt + iv + encryptedBytes
            return CIPHERTEXT_VERSION_PREFIX + Base64.encodeToString(combined, Base64.NO_WRAP)
        } catch (e: Exception) {
            throw EncodingException("Failed to encode message: ${e.message}", e)
        }
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils.decode`

````kotlin
    fun decode(encodedMessage: String, salt: String): String {
        try {
            if (encodedMessage.startsWith(CIPHERTEXT_VERSION_PREFIX)) {
                val combined = Base64.decode(
                    encodedMessage.removePrefix(CIPHERTEXT_VERSION_PREFIX),
                    Base64.NO_WRAP
                )

                if (combined.size <= PBE_SALT_LENGTH + GCM_IV_LENGTH) {
                    throw DecodingException("Encoded message is too short")
                }

                val pbeSalt = combined.copyOfRange(0, PBE_SALT_LENGTH)
                val iv = combined.copyOfRange(PBE_SALT_LENGTH, PBE_SALT_LENGTH + GCM_IV_LENGTH)
                val encryptedBytes = combined.copyOfRange(PBE_SALT_LENGTH + GCM_IV_LENGTH, combined.size)
                val key = deriveKey(salt, pbeSalt)

                val cipher = Cipher.getInstance(ALGORITHM)
                cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
                val decryptedBytes = cipher.doFinal(encryptedBytes)
                return String(decryptedBytes, StandardCharsets.UTF_8)
            }

            val combined = Base64.decode(encodedMessage, Base64.NO_WRAP)
            
            if (combined.size <= GCM_IV_LENGTH) {
                throw DecodingException("Encoded message is too short")
            }

            val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
            val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
            val key = deriveLegacyKey(salt)
            
            val cipher = Cipher.getInstance(ALGORITHM)
            cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
            val decryptedBytes = cipher.doFinal(encryptedBytes)
            
            return String(decryptedBytes, StandardCharsets.UTF_8)
            
        } catch (e: Exception) {
            throw DecodingException("Failed to decode message: ${e.message}", e)
        }
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils.deriveKey`

````kotlin
    private fun deriveKey(userSalt: String, pbeSalt: ByteArray): SecretKeySpec {
        val spec = PBEKeySpec(
            userSalt.toCharArray(),
            pbeSalt,
            ITERATION_COUNT,
            KEY_LENGTH
        )
        val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
        val keyBytes = factory.generateSecret(spec).encoded
        return SecretKeySpec(keyBytes, KEY_ALGORITHM)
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
        val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
        val keyBytes = factory.generateSecret(spec).encoded
        return SecretKeySpec(keyBytes, KEY_ALGORITHM)
    }
````

#### `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` — `HashUtils.isValidEncodedMessage`

````kotlin
    fun isValidEncodedMessage(encodedMessage: String): Boolean {
        return try {
            val isVersioned = encodedMessage.startsWith(CIPHERTEXT_VERSION_PREFIX)
            val encodedPayload = if (isVersioned) {
                encodedMessage.removePrefix(CIPHERTEXT_VERSION_PREFIX)
            } else {
                encodedMessage
            }
            val decoded = Base64.decode(encodedPayload, Base64.NO_WRAP)
            if (isVersioned) {
                decoded.size > PBE_SALT_LENGTH + GCM_IV_LENGTH
            } else {
                decoded.size > GCM_IV_LENGTH
            }
        } catch (e: Exception) {
            false
        }
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
index 55c4cbb..84bd6d2 100644
--- a/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
+++ b/app/src/main/java/com/vauth/salty/utils/HashUtils.kt
@@ -18,11 +18,15 @@ object HashUtils {
     private const val ITERATION_COUNT = 600000 
     private const val KEY_LENGTH = 256
     private const val GCM_IV_LENGTH = 12
+    private const val PBE_SALT_LENGTH = 16
+    private const val CIPHERTEXT_VERSION_PREFIX = "v1:"
     private const val GCM_TAG_LENGTH_BITS = 128
 
     fun encode(message: String, salt: String): String {
         try {
-            val key = deriveKey(salt)
+            val pbeSalt = ByteArray(PBE_SALT_LENGTH)
+            SecureRandom().nextBytes(pbeSalt)
+            val key = deriveKey(salt, pbeSalt)
             
             val iv = ByteArray(GCM_IV_LENGTH)
             SecureRandom().nextBytes(iv)
@@ -31,8 +35,8 @@ object HashUtils {
             cipher.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
             
             val encryptedBytes = cipher.doFinal(message.toByteArray(StandardCharsets.UTF_8))
-            val combined = iv + encryptedBytes
-            return Base64.encodeToString(combined, Base64.NO_WRAP)
+            val combined = pbeSalt + iv + encryptedBytes
+            return CIPHERTEXT_VERSION_PREFIX + Base64.encodeToString(combined, Base64.NO_WRAP)
         } catch (e: Exception) {
             throw EncodingException("Failed to encode message: ${e.message}", e)
         }
@@ -40,6 +44,27 @@ object HashUtils {
 
     fun decode(encodedMessage: String, salt: String): String {
         try {
+            if (encodedMessage.startsWith(CIPHERTEXT_VERSION_PREFIX)) {
+                val combined = Base64.decode(
+                    encodedMessage.removePrefix(CIPHERTEXT_VERSION_PREFIX),
+                    Base64.NO_WRAP
+                )
+
+                if (combined.size <= PBE_SALT_LENGTH + GCM_IV_LENGTH) {
+                    throw DecodingException("Encoded message is too short")
+                }
+
+                val pbeSalt = combined.copyOfRange(0, PBE_SALT_LENGTH)
+                val iv = combined.copyOfRange(PBE_SALT_LENGTH, PBE_SALT_LENGTH + GCM_IV_LENGTH)
+                val encryptedBytes = combined.copyOfRange(PBE_SALT_LENGTH + GCM_IV_LENGTH, combined.size)
+                val key = deriveKey(salt, pbeSalt)
+
+                val cipher = Cipher.getInstance(ALGORITHM)
+                cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
+                val decryptedBytes = cipher.doFinal(encryptedBytes)
+                return String(decryptedBytes, StandardCharsets.UTF_8)
+            }
+
             val combined = Base64.decode(encodedMessage, Base64.NO_WRAP)
             
             if (combined.size <= GCM_IV_LENGTH) {
@@ -48,7 +73,7 @@ object HashUtils {
 
             val iv = combined.copyOfRange(0, GCM_IV_LENGTH)
             val encryptedBytes = combined.copyOfRange(GCM_IV_LENGTH, combined.size)
-            val key = deriveKey(salt)
+            val key = deriveLegacyKey(salt)
             
             val cipher = Cipher.getInstance(ALGORITHM)
             cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
@@ -67,7 +92,19 @@ object HashUtils {
         return hashBytes.joinToString("") { "%02x".format(it) }
     }
     
-    private fun deriveKey(userSalt: String): SecretKeySpec {
+    private fun deriveKey(userSalt: String, pbeSalt: ByteArray): SecretKeySpec {
+        val spec = PBEKeySpec(
+            userSalt.toCharArray(),
+            pbeSalt,
+            ITERATION_COUNT,
+            KEY_LENGTH
+        )
+        val factory = SecretKeyFactory.getInstance(SECRET_KEY_FACTORY_ALGORITHM)
+        val keyBytes = factory.generateSecret(spec).encoded
+        return SecretKeySpec(keyBytes, KEY_ALGORITHM)
+    }
+
+    private fun deriveLegacyKey(userSalt: String): SecretKeySpec {
         val appSalt = BuildConfig.APP_SALT.toByteArray(StandardCharsets.UTF_8)
         val combinedSalt = appSalt + userSalt.toByteArray(StandardCharsets.UTF_8)
         
@@ -84,8 +121,18 @@ object HashUtils {
     
     fun isValidEncodedMessage(encodedMessage: String): Boolean {
         return try {
-            val decoded = Base64.decode(encodedMessage, Base64.NO_WRAP)
-            decoded.size > GCM_IV_LENGTH
+            val isVersioned = encodedMessage.startsWith(CIPHERTEXT_VERSION_PREFIX)
+            val encodedPayload = if (isVersioned) {
+                encodedMessage.removePrefix(CIPHERTEXT_VERSION_PREFIX)
+            } else {
+                encodedMessage
+            }
+            val decoded = Base64.decode(encodedPayload, Base64.NO_WRAP)
+            if (isVersioned) {
+                decoded.size > PBE_SALT_LENGTH + GCM_IV_LENGTH
+            } else {
+                decoded.size > GCM_IV_LENGTH
+            }
         } catch (e: Exception) {
             false
         }
````
