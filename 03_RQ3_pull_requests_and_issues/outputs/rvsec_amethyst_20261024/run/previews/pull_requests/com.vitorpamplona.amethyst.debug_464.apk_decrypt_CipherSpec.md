<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Create a fresh Cipher for each crypto operation

**Repository:** `vitorpamplona/amethyst`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `294a8d75d483` |
| Solution revision | `d9fabaaed3` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `8c2129ed9f302772f482d92d5211c45ce590fbaf` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 294a8d75d483
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that JVM `SecretEncryption` retains one `Cipher` per thread while encrypting and decrypting data. After `doFinal`, a later call reinitializes that same instance, which violates the `CipherSpec` usage rule.

I now create a new `Cipher` for every encrypt and decrypt operation. This keeps the existing transformation, IV-prefixed ciphertext format, IV extraction, GCM tag length, cached-key invalidation, logging, and exception propagation unchanged while ensuring no `Cipher` instance is initialized again after its operation completes.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:amethyst:assembleFdroidDebug`).

AI assistance was used for this contribution.

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt` — `GCM_TAG_LENGTH_BITS`

````kotlin
// Deleted: GCM_TAG_LENGTH_BITS
````

#### `commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt` — `SecretEncryption.ciphers`

````kotlin
// Deleted: SecretEncryption.ciphers
````

#### `commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt` — `SecretEncryption.encrypt`

````kotlin
    actual fun encrypt(bytes: ByteArray): ByteArray {
        try {
            val cipher = Cipher.getInstance(TRANSFORMATION)
            cipher.init(Cipher.ENCRYPT_MODE, getKey())
            return cipher.iv + cipher.doFinal(bytes)
        } catch (e: Exception) {
            cachedKey = null
            Log.e(TAG, "encrypt() failed: ${e.message}", e)
            throw e
        }
    }
````

#### `commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt` — `SecretEncryption.decrypt`

````kotlin
    actual fun decrypt(bytes: ByteArray): ByteArray? {
        try {
            val iv = bytes.copyOfRange(0, GCM_IV_LENGTH)
            val data = bytes.copyOfRange(GCM_IV_LENGTH, bytes.size)
            val cipher = Cipher.getInstance(TRANSFORMATION)
            cipher.init(Cipher.DECRYPT_MODE, getKey(), GCMParameterSpec(128, iv))
            return cipher.doFinal(data)
        } catch (e: Exception) {
            cachedKey = null
            Log.e(TAG, "decrypt() failed (input ${bytes.size} bytes): ${e.message}", e)
            throw e
        }
    }
````

### Unified diff

````diff
diff --git a/commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt b/commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt
index c11b1505..a7f6a586 100644
--- a/commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt
+++ b/commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt
@@ -54,17 +54,11 @@ actual class SecretEncryption internal constructor(
         private const val ALGORITHM = "AES"
         private const val KEY_SIZE_BYTES = 32
         private const val GCM_IV_LENGTH = 12
-        private const val GCM_TAG_LENGTH_BITS = 128
         private const val KEY_FILE_NAME = "secret.key"
 
         internal fun defaultKeyFile(): File = File(appDataDir, KEY_FILE_NAME)
     }
 
-    // A Cipher holds the state of the operation in progress, so two coroutines
-    // encrypting through one instance would corrupt each other's output. One
-    // per thread, matching the Android actual.
-    private val ciphers = ThreadLocal.withInitial { Cipher.getInstance(TRANSFORMATION) }
-
     @Volatile
     private var cachedKey: SecretKey? = null
 
@@ -107,7 +101,7 @@ actual class SecretEncryption internal constructor(
 
     actual fun encrypt(bytes: ByteArray): ByteArray {
         try {
-            val cipher = ciphers.get()
+            val cipher = Cipher.getInstance(TRANSFORMATION)
             cipher.init(Cipher.ENCRYPT_MODE, getKey())
             return cipher.iv + cipher.doFinal(bytes)
         } catch (e: Exception) {
@@ -121,8 +115,8 @@ actual class SecretEncryption internal constructor(
         try {
             val iv = bytes.copyOfRange(0, GCM_IV_LENGTH)
             val data = bytes.copyOfRange(GCM_IV_LENGTH, bytes.size)
-            val cipher = ciphers.get()
-            cipher.init(Cipher.DECRYPT_MODE, getKey(), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
+            val cipher = Cipher.getInstance(TRANSFORMATION)
+            cipher.init(Cipher.DECRYPT_MODE, getKey(), GCMParameterSpec(128, iv))
             return cipher.doFinal(data)
         } catch (e: Exception) {
             cachedKey = null
````
