<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Version encryption keys while preserving legacy decryption

**Repository:** `yogeshpaliyal/KeyPass`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `f405a4bcc73a` |
| Solution revision | `9024169647` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `failed` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is failed; commit hash is missing.

---

Today, `decrypt` passes a key to `Cipher.init` whose generator rvsec did not observe while the app ran. That violates rvsec’s `CipherSpec` usage rule in plain terms: the tool cannot trace where that decryption key came from.

I updated `CryptoManager` to encrypt with the versioned `secret.v1` key, write a version marker and fresh randomized IV, and reserve the historical `secret` key for legacy decryption. I also added instrumentation coverage for new records, distinct IVs, legacy records, and `UserSettingsSerializer` reads. This is safe because existing ciphertext continues through the legacy branch while new ciphertext uses the active key format.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`CryptoManagerMigrationTest.kt`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt` — `CryptoManager.getKey, CryptoManager.encrypt, CryptoManager.decrypt`

````kotlin
class CryptoManager {
    private val keyStore = KeyStore.getInstance("AndroidKeyStore").apply {
        load(null)
    }

    private fun getKey(): SecretKey {
        val existingKey = keyStore.getEntry(ACTIVE_KEY_ALIAS, null) as? KeyStore.SecretKeyEntry
        return existingKey?.secretKey ?: createKey()
    }

    private fun getLegacyKey(): SecretKey {
        val legacyKey = keyStore.getEntry(LEGACY_KEY_ALIAS, null) as? KeyStore.SecretKeyEntry
        return legacyKey?.secretKey
            ?: throw IllegalStateException("Legacy encryption key is unavailable")
    }

    private fun createKey(): SecretKey {
        return KeyGenerator.getInstance(ALGORITHM).apply {
            init(
                KeyGenParameterSpec.Builder(
                    ACTIVE_KEY_ALIAS,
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

    fun encrypt(bytes: ByteArray, outputStream: OutputStream) {
        val cipher = Cipher.getInstance(TRANSFORMATION)
        cipher.init(Cipher.ENCRYPT_MODE, getKey(), java.security.SecureRandom())

        val blockSize = cipher.blockSize
        val iv = cipher.iv
        require(iv.size == IV_SIZE) { "Unexpected IV size" }

        outputStream.use {
            it.write(FORMAT_VERSION)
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

    fun decrypt(inputStream: InputStream): ByteArray {
        return inputStream.use { input ->
            val formatMarker = readRequiredByte(input)
            val key: SecretKey
            val iv: ByteArray

            if (formatMarker == FORMAT_VERSION) {
                val ivSize = readRequiredByte(input)
                require(ivSize == IV_SIZE) { "Unsupported IV size" }
                key = getKey()
                iv = readExactly(input, ivSize)
            } else {
                require(formatMarker == IV_SIZE) { "Unsupported ciphertext format" }
                key = getLegacyKey()
                iv = readExactly(input, formatMarker)
            }

            val cipher = Cipher.getInstance(TRANSFORMATION)
            cipher.init(Cipher.DECRYPT_MODE, key, IvParameterSpec(iv))

            val blockSize = cipher.blockSize
            val buffer = ByteArray(blockSize)
            val byteArrayOutputStream = ByteArrayOutputStream()

            var bytesRead = input.read(buffer)
            while (bytesRead != -1) {
                val decryptedBytes = cipher.update(buffer, 0, bytesRead)
                if (decryptedBytes != null) {
                    byteArrayOutputStream.write(decryptedBytes)
                }
                bytesRead = input.read(buffer)
            }

            val finalDecryptedBytes = cipher.doFinal()
            byteArrayOutputStream.write(finalDecryptedBytes)
            byteArrayOutputStream.toByteArray()
        }
    }

    private fun readRequiredByte(inputStream: InputStream): Int {
        return inputStream.read().also { value ->
            require(value != -1) { "Unexpected end of ciphertext" }
        }
    }

    private fun readExactly(inputStream: InputStream, size: Int): ByteArray {
        val bytes = ByteArray(size)
        var offset = 0
        while (offset < bytes.size) {
            val bytesRead = inputStream.read(bytes, offset, bytes.size - offset)
            require(bytesRead != -1) { "Unexpected end of ciphertext" }
            offset += bytesRead
        }
        return bytes
    }

    companion object {
        private const val ALGORITHM = KeyProperties.KEY_ALGORITHM_AES
        private const val BLOCK_MODE = KeyProperties.BLOCK_MODE_CBC
        private const val PADDING = KeyProperties.ENCRYPTION_PADDING_PKCS7
        private const val TRANSFORMATION = "$ALGORITHM/$BLOCK_MODE/$PADDING"
        private const val LEGACY_KEY_ALIAS = "secret"
        private const val ACTIVE_KEY_ALIAS = "secret.v1"
        private const val FORMAT_VERSION = 1
        private const val IV_SIZE = 16
    }
}
````

#### `common/src/androidTest/java/com/yogeshpaliyal/common/utils/CryptoManagerMigrationTest.kt` — `CryptoManagerMigrationTest`

````kotlin
package com.yogeshpaliyal.common.utils

import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import androidx.test.ext.junit.runners.AndroidJUnit4
import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.security.KeyStore
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicReference
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.spec.IvParameterSpec
import kotlin.coroutines.Continuation
import kotlin.coroutines.EmptyCoroutineContext
import kotlin.coroutines.startCoroutine
import org.junit.After
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CryptoManagerMigrationTest {

    @Before
    fun setUp() {
        deleteTestAliases()
    }

    @After
    fun tearDown() {
        deleteTestAliases()
    }

    @Test
    fun firstUseEncryptsAndDecryptsWithTheVersionedGeneratedKey() {
        val plaintext = "first-use plaintext".toByteArray(Charsets.UTF_8)
        val encrypted = encrypt(plaintext)

        assertEquals(FORMAT_VERSION, encrypted[0].toInt())
        assertEquals(IV_LENGTH, encrypted[1].toInt())
        assertNotNull(keyStore().getKey(ACTIVE_ALIAS, null))
        assertNull(keyStore().getKey(LEGACY_ALIAS, null))
        assertArrayEquals(plaintext, CryptoManager().decrypt(ByteArrayInputStream(encrypted)))
    }

    @Test
    fun samePlaintextProducesDistinctIvBoundVersionedRecords() {
        val plaintext = "repeated plaintext".toByteArray(Charsets.UTF_8)
        val firstRecord = encrypt(plaintext)
        val secondRecord = encrypt(plaintext)

        assertEquals(FORMAT_VERSION, firstRecord[0].toInt())
        assertEquals(FORMAT_VERSION, secondRecord[0].toInt())
        assertEquals(IV_LENGTH, firstRecord[1].toInt())
        assertEquals(IV_LENGTH, secondRecord[1].toInt())
        assertFalse(firstRecord.copyOfRange(2, 2 + IV_LENGTH).contentEquals(secondRecord.copyOfRange(2, 2 + IV_LENGTH)))
        assertArrayEquals(plaintext, CryptoManager().decrypt(ByteArrayInputStream(firstRecord)))
        assertArrayEquals(plaintext, CryptoManager().decrypt(ByteArrayInputStream(secondRecord)))
    }

    @Test
    fun decryptsHistoricalAliasAndFormatFixture() {
        val plaintext = "legacy fixture plaintext".toByteArray(Charsets.UTF_8)
        val legacyRecord = createLegacyFixture(plaintext)

        assertArrayEquals(plaintext, CryptoManager().decrypt(ByteArrayInputStream(legacyRecord)))
    }

    @Test
    fun serializerReadsUserSettingsJsonFromVersionedAndLegacyRecords() {
        val userSettingsJson = "{}".toByteArray(Charsets.UTF_8)
        val versionedRecord = encrypt(userSettingsJson)
        val legacyRecord = createLegacyFixture(userSettingsJson)
        val serializer = UserSettingsSerializer(CryptoManager())

        assertNotNull(await { serializer.readFrom(ByteArrayInputStream(versionedRecord)) })
        assertNotNull(await { serializer.readFrom(ByteArrayInputStream(legacyRecord)) })
    }

    private fun encrypt(plaintext: ByteArray): ByteArray {
        val output = ByteArrayOutputStream()
        CryptoManager().encrypt(plaintext, output)
        return output.toByteArray()
    }

    private fun createLegacyFixture(plaintext: ByteArray): ByteArray {
        val keyGenerator = KeyGenerator.getInstance(
            KeyProperties.KEY_ALGORITHM_AES,
            ANDROID_KEY_STORE,
        )
        val keySpec = KeyGenParameterSpec.Builder(
            LEGACY_ALIAS,
            KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT,
        )
            .setBlockModes(KeyProperties.BLOCK_MODE_CBC)
            .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_PKCS7)
            .build()
        val key = keyGenerator.apply { init(keySpec) }.generateKey()
        val iv = ByteArray(IV_LENGTH) { it.toByte() }
        val ciphertext = Cipher.getInstance(LEGACY_CIPHER_TRANSFORMATION).run {
            init(Cipher.ENCRYPT_MODE, key, IvParameterSpec(iv))
            doFinal(plaintext)
        }

        return byteArrayOf(IV_LENGTH.toByte()) + iv + ciphertext
    }

    private fun deleteTestAliases() {
        keyStore().apply {
            if (containsAlias(ACTIVE_ALIAS)) {
                deleteEntry(ACTIVE_ALIAS)
            }
            if (containsAlias(LEGACY_ALIAS)) {
                deleteEntry(LEGACY_ALIAS)
            }
        }
    }

    private fun keyStore(): KeyStore = KeyStore.getInstance(ANDROID_KEY_STORE).apply {
        load(null)
    }

    private fun <T> await(block: suspend () -> T): T {
        val result = AtomicReference<Result<T>>()
        val completed = CountDownLatch(1)
        block.startCoroutine(object : Continuation<T> {
            override val context = EmptyCoroutineContext

            override fun resumeWith(value: Result<T>) {
                result.set(value)
                completed.countDown()
            }
        })

        assertTrue("Timed out while reading UserSettings", completed.await(5, TimeUnit.SECONDS))
        return result.get().getOrThrow()
    }

    private companion object {
        const val ACTIVE_ALIAS = "secret.v1"
        const val LEGACY_ALIAS = "secret"
        const val ANDROID_KEY_STORE = "AndroidKeyStore"
        const val LEGACY_CIPHER_TRANSFORMATION = "AES/CBC/PKCS7Padding"
        const val FORMAT_VERSION = 1
        const val IV_LENGTH = 16
    }
}
````

### Unified diff

````diff
diff --git a/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt b/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
index 78e0569..c0b0861 100644
--- a/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
+++ b/common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt
@@ -17,15 +17,21 @@ class CryptoManager {
     }
 
     private fun getKey(): SecretKey {
-        val existingKey = keyStore.getEntry("secret", null) as? KeyStore.SecretKeyEntry
+        val existingKey = keyStore.getEntry(ACTIVE_KEY_ALIAS, null) as? KeyStore.SecretKeyEntry
         return existingKey?.secretKey ?: createKey()
     }
 
+    private fun getLegacyKey(): SecretKey {
+        val legacyKey = keyStore.getEntry(LEGACY_KEY_ALIAS, null) as? KeyStore.SecretKeyEntry
+        return legacyKey?.secretKey
+            ?: throw IllegalStateException("Legacy encryption key is unavailable")
+    }
+
     private fun createKey(): SecretKey {
         return KeyGenerator.getInstance(ALGORITHM).apply {
             init(
                 KeyGenParameterSpec.Builder(
-                    "secret",
+                    ACTIVE_KEY_ALIAS,
                     KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT
                 )
                     .setBlockModes(BLOCK_MODE)
@@ -39,12 +45,14 @@ class CryptoManager {
 
     fun encrypt(bytes: ByteArray, outputStream: OutputStream) {
         val cipher = Cipher.getInstance(TRANSFORMATION)
-        cipher.init(Cipher.ENCRYPT_MODE, getKey())
+        cipher.init(Cipher.ENCRYPT_MODE, getKey(), java.security.SecureRandom())
 
         val blockSize = cipher.blockSize
         val iv = cipher.iv
+        require(iv.size == IV_SIZE) { "Unexpected IV size" }
 
         outputStream.use {
+            it.write(FORMAT_VERSION)
             it.write(iv.size)
             it.write(iv)
 
@@ -64,31 +72,59 @@ class CryptoManager {
     }
 
     fun decrypt(inputStream: InputStream): ByteArray {
-        return inputStream.use {
-            val ivSize = inputStream.read()
-            val iv = ByteArray(ivSize)
-            inputStream.read(iv)
+        return inputStream.use { input ->
+            val formatMarker = readRequiredByte(input)
+            val key: SecretKey
+            val iv: ByteArray
+
+            if (formatMarker == FORMAT_VERSION) {
+                val ivSize = readRequiredByte(input)
+                require(ivSize == IV_SIZE) { "Unsupported IV size" }
+                key = getKey()
+                iv = readExactly(input, ivSize)
+            } else {
+                require(formatMarker == IV_SIZE) { "Unsupported ciphertext format" }
+                key = getLegacyKey()
+                iv = readExactly(input, formatMarker)
+            }
 
             val cipher = Cipher.getInstance(TRANSFORMATION)
-            cipher.init(Cipher.DECRYPT_MODE, getKey(), IvParameterSpec(iv))
+            cipher.init(Cipher.DECRYPT_MODE, key, IvParameterSpec(iv))
 
             val blockSize = cipher.blockSize
             val buffer = ByteArray(blockSize)
             val byteArrayOutputStream = ByteArrayOutputStream()
 
-            var bytesRead = inputStream.read(buffer)
+            var bytesRead = input.read(buffer)
             while (bytesRead != -1) {
                 val decryptedBytes = cipher.update(buffer, 0, bytesRead)
                 if (decryptedBytes != null) {
                     byteArrayOutputStream.write(decryptedBytes)
                 }
-                bytesRead = inputStream.read(buffer)
+                bytesRead = input.read(buffer)
             }
 
             val finalDecryptedBytes = cipher.doFinal()
             byteArrayOutputStream.write(finalDecryptedBytes)
-            return byteArrayOutputStream.toByteArray()
+            byteArrayOutputStream.toByteArray()
+        }
+    }
+
+    private fun readRequiredByte(inputStream: InputStream): Int {
+        return inputStream.read().also { value ->
+            require(value != -1) { "Unexpected end of ciphertext" }
+        }
+    }
+
+    private fun readExactly(inputStream: InputStream, size: Int): ByteArray {
+        val bytes = ByteArray(size)
+        var offset = 0
+        while (offset < bytes.size) {
+            val bytesRead = inputStream.read(bytes, offset, bytes.size - offset)
+            require(bytesRead != -1) { "Unexpected end of ciphertext" }
+            offset += bytesRead
         }
+        return bytes
     }
 
     companion object {
@@ -96,5 +132,9 @@ class CryptoManager {
         private const val BLOCK_MODE = KeyProperties.BLOCK_MODE_CBC
         private const val PADDING = KeyProperties.ENCRYPTION_PADDING_PKCS7
         private const val TRANSFORMATION = "$ALGORITHM/$BLOCK_MODE/$PADDING"
+        private const val LEGACY_KEY_ALIAS = "secret"
+        private const val ACTIVE_KEY_ALIAS = "secret.v1"
+        private const val FORMAT_VERSION = 1
+        private const val IV_SIZE = 16
     }
 }
````
