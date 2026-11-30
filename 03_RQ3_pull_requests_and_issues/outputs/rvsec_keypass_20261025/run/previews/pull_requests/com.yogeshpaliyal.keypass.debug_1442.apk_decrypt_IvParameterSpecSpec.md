<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Preserve randomized IVs in CryptoManager records

**Repository:** `yogeshpaliyal/KeyPass`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `926be6264488` |
| Solution revision | `cda945ef0b` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `387ffc50f31724e876dd1b7282c5597a1c1624cf` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 926be6264488
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that `decrypt` read the size-prefixed IV with a single stream read, which could pass incomplete IV bytes to `IvParameterSpec` when a stream returns short reads. This does not meet the analysis tool’s `IvParameterSpec` usage rule.

I now generate the encryption IV with `SecureRandom`, store that same IV in the existing record format, and fully recover and validate it before decryption. I also reuse the existing Android Keystore key by alias and select the AndroidKeyStore provider when creating one. Instrumentation tests cover short IV reads and malformed or incomplete prefixes, while preserving compatibility with records written by `CryptoManager`.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`CryptoManagerRecordCompatibilityTest.kt`). The project builds with this change (`:app:assembleFreeDebugAndroidTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt` — `CryptoManager.getKey, CryptoManager.createKey`

````kotlin
    private fun getKey(): SecretKey {
        if (!keyStore.containsAlias("secret")) {
            return createKey()
        }

        return (keyStore.getEntry("secret", null) as? KeyStore.SecretKeyEntry)?.secretKey
            ?: throw IllegalStateException("AndroidKeyStore alias secret is not a secret key")
    }

    private fun createKey(): SecretKey {
        return KeyGenerator.getInstance(ALGORITHM, "AndroidKeyStore").apply {
            init(
                KeyGenParameterSpec.Builder(
                    "secret",
                    KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT
                )
                    .setBlockModes(BLOCK_MODE)
                    .setEncryptionPaddings(PADDING)
                    .setUserAuthenticationRequired(false)
                    .setRandomizedEncryptionRequired(true)
                    .build()
            )
        }.generateKey()
    }
````

#### `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt` — `CryptoManager.encrypt`

````kotlin
    fun encrypt(bytes: ByteArray, outputStream: OutputStream) {
        val cipher = Cipher.getInstance(TRANSFORMATION)
        val iv = ByteArray(cipher.blockSize)
        java.security.SecureRandom().nextBytes(iv)
        cipher.init(Cipher.ENCRYPT_MODE, getKey(), IvParameterSpec(iv))

        val blockSize = cipher.blockSize

        outputStream.use {
            it.write(iv.size)
            it.write(iv)

            var offset = 0
            while (offset < bytes.size) {
                val blockSizeToWrite = Math.min(blockSize, bytes.size - offset)
                val encryptedBytes = cipher.update(bytes, offset, blockSizeToWrite)
                if (encryptedBytes != null) {
                    it.write(encryptedBytes)
                }
                offset += blockSizeToWrite
            }

            val finalEncryptedBytes = cipher.doFinal()
            it.write(finalEncryptedBytes)
        }
    }
````

#### `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt` — `CryptoManager.decrypt`

````kotlin
    fun decrypt(inputStream: InputStream): ByteArray {
        return inputStream.use { stream ->
            val cipher = Cipher.getInstance(TRANSFORMATION)
            val ivSize = stream.read()
            require(ivSize == cipher.blockSize) { "Invalid IV size" }

            val iv = ByteArray(ivSize)
            var ivOffset = 0
            while (ivOffset < iv.size) {
                val bytesRead = stream.read(iv, ivOffset, iv.size - ivOffset)
                when {
                    bytesRead < 0 -> throw IllegalArgumentException("Incomplete IV")
                    bytesRead == 0 -> {
                        val nextByte = stream.read()
                        if (nextByte < 0) {
                            throw IllegalArgumentException("Incomplete IV")
                        }
                        iv[ivOffset++] = nextByte.toByte()
                    }
                    else -> ivOffset += bytesRead
                }
            }

            cipher.init(Cipher.DECRYPT_MODE, getKey(), IvParameterSpec(iv))

            val blockSize = cipher.blockSize
            val buffer = ByteArray(blockSize)
            val byteArrayOutputStream = ByteArrayOutputStream()

            var bytesRead = stream.read(buffer)
            while (bytesRead != -1) {
                val decryptedBytes = cipher.update(buffer, 0, bytesRead)
                if (decryptedBytes != null) {
                    byteArrayOutputStream.write(decryptedBytes)
                }
                bytesRead = stream.read(buffer)
            }

            val finalDecryptedBytes = cipher.doFinal()
            byteArrayOutputStream.write(finalDecryptedBytes)
            return byteArrayOutputStream.toByteArray()
        }
    }
````

#### `app/src/androidTest/java/com/yogeshpaliyal/keypass/CryptoManagerRecordCompatibilityTest.kt` — `CryptoManagerRecordCompatibilityTest`

````kotlin
package com.yogeshpaliyal.keypass

import androidx.test.ext.junit.runners.AndroidJUnit4
import com.yogeshpaliyal.common.utils.CryptoManager
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertTrue
import org.junit.Assert.fail
import org.junit.Test
import org.junit.runner.RunWith
import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.io.InputStream

@RunWith(AndroidJUnit4::class)
class CryptoManagerRecordCompatibilityTest {

    @Test
    fun decryptsRecordUsingItsStoredIvWhenPrefixArrivesInShortReads() {
        val cryptoManager = newCryptoManager()
        val plaintext = "record IV must be read from the encrypted record".encodeToByteArray()
        val record = encryptedRecord(cryptoManager, plaintext)

        val decrypted = cryptoManager.decrypt(
            ShortReadInputStream(ByteArrayInputStream(record))
        )

        assertArrayEquals(plaintext, decrypted)
    }

    @Test
    fun rejectsMalformedAndIncompleteIvPrefixes() {
        val cryptoManager = newCryptoManager()
        val record = encryptedRecord(cryptoManager, "prefix validation".encodeToByteArray())
        val ivLength = record[0].toInt() and 0xff

        assertTrue("An encrypted record must contain an IV", ivLength > 0)
        assertDecryptionFails(cryptoManager, byteArrayOf(0))
        assertDecryptionFails(cryptoManager, record.copyOf(1 + ivLength - 1))
    }

    private fun encryptedRecord(cryptoManager: CryptoManager, plaintext: ByteArray): ByteArray {
        return ByteArrayOutputStream().use { output ->
            cryptoManager.encrypt(plaintext, output)
            output.toByteArray()
        }
    }

    private fun assertDecryptionFails(cryptoManager: CryptoManager, record: ByteArray) {
        try {
            cryptoManager.decrypt(ByteArrayInputStream(record))
            fail("Malformed or incomplete IV prefixes must not be decrypted")
        } catch (_: Exception) {
            // The record was rejected rather than decrypted using an incomplete IV.
        }
    }

    private fun newCryptoManager(): CryptoManager {
        val constructor = CryptoManager::class.java.getDeclaredConstructor()
        constructor.isAccessible = true
        return constructor.newInstance()
    }

    private class ShortReadInputStream(private val delegate: InputStream) : InputStream() {
        override fun read(): Int = delegate.read()

        override fun read(buffer: ByteArray, offset: Int, length: Int): Int {
            if (length == 0) {
                return 0
            }
            return delegate.read(buffer, offset, 1)
        }

        override fun close() {
            delegate.close()
        }
    }
}
````

### Unified diff

````diff
diff --git a/app/src/androidTest/java/com/yogeshpaliyal/keypass/CryptoManagerRecordCompatibilityTest.kt b/app/src/androidTest/java/com/yogeshpaliyal/keypass/CryptoManagerRecordCompatibilityTest.kt
new file mode 100644
index 0000000..ff0111c
--- /dev/null
+++ b/app/src/androidTest/java/com/yogeshpaliyal/keypass/CryptoManagerRecordCompatibilityTest.kt
@@ -0,0 +1,77 @@
+package com.yogeshpaliyal.keypass
+
+import androidx.test.ext.junit.runners.AndroidJUnit4
+import com.yogeshpaliyal.common.utils.CryptoManager
+import org.junit.Assert.assertArrayEquals
+import org.junit.Assert.assertTrue
+import org.junit.Assert.fail
+import org.junit.Test
+import org.junit.runner.RunWith
+import java.io.ByteArrayInputStream
+import java.io.ByteArrayOutputStream
+import java.io.InputStream
+
+@RunWith(AndroidJUnit4::class)
+class CryptoManagerRecordCompatibilityTest {
+
+    @Test
+    fun decryptsRecordUsingItsStoredIvWhenPrefixArrivesInShortReads() {
+        val cryptoManager = newCryptoManager()
+        val plaintext = "record IV must be read from the encrypted record".encodeToByteArray()
+        val record = encryptedRecord(cryptoManager, plaintext)
+
+        val decrypted = cryptoManager.decrypt(
+            ShortReadInputStream(ByteArrayInputStream(record))
+        )
+
+        assertArrayEquals(plaintext, decrypted)
+    }
+
+    @Test
+    fun rejectsMalformedAndIncompleteIvPrefixes() {
+        val cryptoManager = newCryptoManager()
+        val record = encryptedRecord(cryptoManager, "prefix validation".encodeToByteArray())
+        val ivLength = record[0].toInt() and 0xff
+
+        assertTrue("An encrypted record must contain an IV", ivLength > 0)
+        assertDecryptionFails(cryptoManager, byteArrayOf(0))
+        assertDecryptionFails(cryptoManager, record.copyOf(1 + ivLength - 1))
+    }
+
+    private fun encryptedRecord(cryptoManager: CryptoManager, plaintext: ByteArray): ByteArray {
+        return ByteArrayOutputStream().use { output ->
+            cryptoManager.encrypt(plaintext, output)
+            output.toByteArray()
+        }
+    }
+
+    private fun assertDecryptionFails(cryptoManager: CryptoManager, record: ByteArray) {
+        try {
+            cryptoManager.decrypt(ByteArrayInputStream(record))
+            fail("Malformed or incomplete IV prefixes must not be decrypted")
+        } catch (_: Exception) {
+            // The record was rejected rather than decrypted using an incomplete IV.
+        }
+    }
+
+    private fun newCryptoManager(): CryptoManager {
+        val constructor = CryptoManager::class.java.getDeclaredConstructor()
+        constructor.isAccessible = true
+        return constructor.newInstance()
+    }
+
+    private class ShortReadInputStream(private val delegate: InputStream) : InputStream() {
+        override fun read(): Int = delegate.read()
+
+        override fun read(buffer: ByteArray, offset: Int, length: Int): Int {
+            if (length == 0) {
+                return 0
+            }
+            return delegate.read(buffer, offset, 1)
+        }
+
+        override fun close() {
+            delegate.close()
+        }
+    }
+}
diff --git a/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt b/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
index 78e0569..5e7dc35 100644
--- a/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
+++ b/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
@@ -17,12 +17,16 @@ class CryptoManager {
     }
 
     private fun getKey(): SecretKey {
-        val existingKey = keyStore.getEntry("secret", null) as? KeyStore.SecretKeyEntry
-        return existingKey?.secretKey ?: createKey()
+        if (!keyStore.containsAlias("secret")) {
+            return createKey()
+        }
+
+        return (keyStore.getEntry("secret", null) as? KeyStore.SecretKeyEntry)?.secretKey
+            ?: throw IllegalStateException("AndroidKeyStore alias secret is not a secret key")
     }
 
     private fun createKey(): SecretKey {
-        return KeyGenerator.getInstance(ALGORITHM).apply {
+        return KeyGenerator.getInstance(ALGORITHM, "AndroidKeyStore").apply {
             init(
                 KeyGenParameterSpec.Builder(
                     "secret",
@@ -39,10 +43,11 @@ class CryptoManager {
 
     fun encrypt(bytes: ByteArray, outputStream: OutputStream) {
         val cipher = Cipher.getInstance(TRANSFORMATION)
-        cipher.init(Cipher.ENCRYPT_MODE, getKey())
+        val iv = ByteArray(cipher.blockSize)
+        java.security.SecureRandom().nextBytes(iv)
+        cipher.init(Cipher.ENCRYPT_MODE, getKey(), IvParameterSpec(iv))
 
         val blockSize = cipher.blockSize
-        val iv = cipher.iv
 
         outputStream.use {
             it.write(iv.size)
@@ -64,25 +69,41 @@ class CryptoManager {
     }
 
     fun decrypt(inputStream: InputStream): ByteArray {
-        return inputStream.use {
-            val ivSize = inputStream.read()
+        return inputStream.use { stream ->
+            val cipher = Cipher.getInstance(TRANSFORMATION)
+            val ivSize = stream.read()
+            require(ivSize == cipher.blockSize) { "Invalid IV size" }
+
             val iv = ByteArray(ivSize)
-            inputStream.read(iv)
+            var ivOffset = 0
+            while (ivOffset < iv.size) {
+                val bytesRead = stream.read(iv, ivOffset, iv.size - ivOffset)
+                when {
+                    bytesRead < 0 -> throw IllegalArgumentException("Incomplete IV")
+                    bytesRead == 0 -> {
+                        val nextByte = stream.read()
+                        if (nextByte < 0) {
+                            throw IllegalArgumentException("Incomplete IV")
+                        }
+                        iv[ivOffset++] = nextByte.toByte()
+                    }
+                    else -> ivOffset += bytesRead
+                }
+            }
 
-            val cipher = Cipher.getInstance(TRANSFORMATION)
             cipher.init(Cipher.DECRYPT_MODE, getKey(), IvParameterSpec(iv))
 
             val blockSize = cipher.blockSize
             val buffer = ByteArray(blockSize)
             val byteArrayOutputStream = ByteArrayOutputStream()
 
-            var bytesRead = inputStream.read(buffer)
+            var bytesRead = stream.read(buffer)
             while (bytesRead != -1) {
                 val decryptedBytes = cipher.update(buffer, 0, bytesRead)
                 if (decryptedBytes != null) {
                     byteArrayOutputStream.write(decryptedBytes)
                 }
-                bytesRead = inputStream.read(buffer)
+                bytesRead = stream.read(buffer)
             }
 
             val finalDecryptedBytes = cipher.doFinal()
````
