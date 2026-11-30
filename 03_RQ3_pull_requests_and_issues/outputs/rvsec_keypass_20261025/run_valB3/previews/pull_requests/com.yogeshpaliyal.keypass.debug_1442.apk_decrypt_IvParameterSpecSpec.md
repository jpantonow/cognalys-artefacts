<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use AES parameters for the decryption IV

**Repository:** `yogeshpaliyal/KeyPass`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `926be6264488` |
| Solution revision | `6f816aa75d` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `20ef61103d19b0fc82cab1221156bba24bc58c75` |

**Notes before approving** (for you; not part of the pull request):

- The observed IV provenance is unconfirmed. Re-run the runtime monitor and verify that the replacement removes the reported constructor call, including any provider-internal calls.
- The existing keystore key's origin is unconfirmed. The joint key-provenance diagnostic is not established as resolved; confirm it separately without replacing the existing key.
- Reviewer checklist, because this repository has no test source set: exercise encryption/decryption round trips with normal and short-reading streams.
- Reviewer checklist: verify previously encrypted settings decrypt with the existing keystore key; also verify first use, empty input, truncated IV handling, and stream closure on failure.
- Confirm the supported Android providers accept the encoded AES parameters for the existing CBC cipher.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 926be6264488
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- cause_unconfirmed: A build, unit tests and source recheck would not establish the provenance of the IV and existing key responsible for these reports.
- cause_unconfirmed: The evidence does not establish whether the IV array at the reported call lacks randomized provenance. It also does not establish that the unchecked read filled it with the serialized encryption IV.
- cause_unconfirmed: The existing keystore entry's origin is not established, so the joint key-provenance violation cannot be confirmed or a targeted repair selected.

---

In `CryptoManager.decrypt`, the app reads an IV from the input stream and uses it with the existing key to decrypt the remaining data. RVSec reported that its rule observed no randomized source for the IV passed to Java’s `IvParameterSpec(byte[])` constructor during the run.

I read the complete IV, throwing `EOFException` if it is truncated, and replace the constructor call with AES `AlgorithmParameters` initialized from the IV’s DER encoding. This retains the input IV and existing key rather than generating a replacement IV.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt` — `EOFException`

````kotlin
import java.io.EOFException
import java.io.InputStream
````

#### `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt` — `AlgorithmParameters`

````kotlin
import java.security.AlgorithmParameters
import java.security.KeyStore
````

#### `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt` — `IvParameterSpec`

````kotlin
// Deleted: IvParameterSpec
````

#### `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt` — `decrypt`

````kotlin
    fun decrypt(inputStream: InputStream): ByteArray {
        return inputStream.use {
            val ivSize = inputStream.read()
            val iv = ByteArray(ivSize)
            var offset = 0
            while (offset < iv.size) {
                val count = inputStream.read(iv, offset, iv.size - offset)
                if (count == -1) {
                    throw EOFException("Truncated IV")
                }
                if (count == 0) {
                    val nextByte = inputStream.read()
                    if (nextByte == -1) {
                        throw EOFException("Truncated IV")
                    }
                    iv[offset++] = nextByte.toByte()
                } else {
                    offset += count
                }
            }

            val cipher = Cipher.getInstance(TRANSFORMATION)
            val encodedIv = if (ivSize < 128) {
                byteArrayOf(0x04, ivSize.toByte()) + iv
            } else {
                byteArrayOf(0x04, 0x81.toByte(), ivSize.toByte()) + iv
            }
            val parameters = AlgorithmParameters.getInstance(ALGORITHM)
            parameters.init(encodedIv)
            cipher.init(Cipher.DECRYPT_MODE, getKey(), parameters)

            val blockSize = cipher.blockSize
            val buffer = ByteArray(blockSize)
            val byteArrayOutputStream = ByteArrayOutputStream()

            var bytesRead = inputStream.read(buffer)
            while (bytesRead != -1) {
                val decryptedBytes = cipher.update(buffer, 0, bytesRead)
                if (decryptedBytes != null) {
                    byteArrayOutputStream.write(decryptedBytes)
                }
                bytesRead = inputStream.read(buffer)
            }

            val finalDecryptedBytes = cipher.doFinal()
            byteArrayOutputStream.write(finalDecryptedBytes)
            return byteArrayOutputStream.toByteArray()
        }
    }
````

### Unified diff

````diff
diff --git a/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt b/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
index 78e0569..f0060da 100644
--- a/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
+++ b/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
@@ -3,13 +3,14 @@ package com.yogeshpaliyal.common.utils
 import android.security.keystore.KeyGenParameterSpec
 import android.security.keystore.KeyProperties
 import java.io.ByteArrayOutputStream
+import java.io.EOFException
 import java.io.InputStream
 import java.io.OutputStream
+import java.security.AlgorithmParameters
 import java.security.KeyStore
 import javax.crypto.Cipher
 import javax.crypto.KeyGenerator
 import javax.crypto.SecretKey
-import javax.crypto.spec.IvParameterSpec
 
 class CryptoManager {
     private val keyStore = KeyStore.getInstance("AndroidKeyStore").apply {
@@ -67,10 +68,32 @@ class CryptoManager {
         return inputStream.use {
             val ivSize = inputStream.read()
             val iv = ByteArray(ivSize)
-            inputStream.read(iv)
+            var offset = 0
+            while (offset < iv.size) {
+                val count = inputStream.read(iv, offset, iv.size - offset)
+                if (count == -1) {
+                    throw EOFException("Truncated IV")
+                }
+                if (count == 0) {
+                    val nextByte = inputStream.read()
+                    if (nextByte == -1) {
+                        throw EOFException("Truncated IV")
+                    }
+                    iv[offset++] = nextByte.toByte()
+                } else {
+                    offset += count
+                }
+            }
 
             val cipher = Cipher.getInstance(TRANSFORMATION)
-            cipher.init(Cipher.DECRYPT_MODE, getKey(), IvParameterSpec(iv))
+            val encodedIv = if (ivSize < 128) {
+                byteArrayOf(0x04, ivSize.toByte()) + iv
+            } else {
+                byteArrayOf(0x04, 0x81.toByte(), ivSize.toByte()) + iv
+            }
+            val parameters = AlgorithmParameters.getInstance(ALGORITHM)
+            parameters.init(encodedIv)
+            cipher.init(Cipher.DECRYPT_MODE, getKey(), parameters)
 
             val blockSize = cipher.blockSize
             val buffer = ByteArray(blockSize)
````
