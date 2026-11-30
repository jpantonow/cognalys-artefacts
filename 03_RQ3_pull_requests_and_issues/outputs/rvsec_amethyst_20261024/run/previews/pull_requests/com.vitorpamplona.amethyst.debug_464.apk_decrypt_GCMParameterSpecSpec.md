<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Generate random IVs for AES-GCM encryption

**Repository:** `vitorpamplona/amethyst`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `39bba5f1270f` |
| Solution revision | `8fbfb7e47f` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `024ea1f576d11022035e74271f2fa040b3ed6357` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 39bba5f1270f
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that encryption relied on the cipher-provided IV, while decryption reads the 12-byte IV from the framed input. Dynamic analysis did not observe the IV material as coming from a randomized source, which violates the tool’s `GCMParameterSpecSpec` usage rule.

I now generate a random 12-byte IV for each encryption, initialize AES-GCM with the existing 128-bit tag parameters, and create a new `Cipher` for every operation. Decryption continues to use the IV carried in its input. This is safe because the public entry points, exception behavior, and `[12-byte IV || encrypted payload]` format remain unchanged.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:amethyst:assembleFdroidDebug`).

AI assistance was used for this contribution.

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt` — `SecretEncryption.ciphers`

````kotlin
// Deleted: SecretEncryption.ciphers
````

#### `commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt` — `SecretEncryption.encrypt and SecretEncryption.decrypt`

````kotlin
    actual fun encrypt(bytes: ByteArray): ByteArray {
        try {
            val iv = ByteArray(GCM_IV_LENGTH).also { SecureRandom().nextBytes(it) }
            val cipher = Cipher.getInstance(TRANSFORMATION)
            cipher.init(Cipher.ENCRYPT_MODE, getKey(), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
            return iv + cipher.doFinal(bytes)
        } catch (e: Exception) {
            cachedKey = null
            Log.e(TAG, "encrypt() failed: ${e.message}", e)
            throw e
        }
    }

    actual fun decrypt(bytes: ByteArray): ByteArray? {
        try {
            val iv = bytes.copyOfRange(0, GCM_IV_LENGTH)
            val data = bytes.copyOfRange(GCM_IV_LENGTH, bytes.size)
            val cipher = Cipher.getInstance(TRANSFORMATION)
            cipher.init(Cipher.DECRYPT_MODE, getKey(), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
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
index c11b1505..6eed0386 100644
--- a/commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt
+++ b/commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt
@@ -60,11 +60,6 @@ actual class SecretEncryption internal constructor(
         internal fun defaultKeyFile(): File = File(appDataDir, KEY_FILE_NAME)
     }
 
-    // A Cipher holds the state of the operation in progress, so two coroutines
-    // encrypting through one instance would corrupt each other's output. One
-    // per thread, matching the Android actual.
-    private val ciphers = ThreadLocal.withInitial { Cipher.getInstance(TRANSFORMATION) }
-
     @Volatile
     private var cachedKey: SecretKey? = null
 
@@ -107,9 +102,10 @@ actual class SecretEncryption internal constructor(
 
     actual fun encrypt(bytes: ByteArray): ByteArray {
         try {
-            val cipher = ciphers.get()
-            cipher.init(Cipher.ENCRYPT_MODE, getKey())
-            return cipher.iv + cipher.doFinal(bytes)
+            val iv = ByteArray(GCM_IV_LENGTH).also { SecureRandom().nextBytes(it) }
+            val cipher = Cipher.getInstance(TRANSFORMATION)
+            cipher.init(Cipher.ENCRYPT_MODE, getKey(), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
+            return iv + cipher.doFinal(bytes)
         } catch (e: Exception) {
             cachedKey = null
             Log.e(TAG, "encrypt() failed: ${e.message}", e)
@@ -121,7 +117,7 @@ actual class SecretEncryption internal constructor(
         try {
             val iv = bytes.copyOfRange(0, GCM_IV_LENGTH)
             val data = bytes.copyOfRange(GCM_IV_LENGTH, bytes.size)
-            val cipher = ciphers.get()
+            val cipher = Cipher.getInstance(TRANSFORMATION)
             cipher.init(Cipher.DECRYPT_MODE, getKey(), GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv))
             return cipher.doFinal(data)
         } catch (e: Exception) {
````
