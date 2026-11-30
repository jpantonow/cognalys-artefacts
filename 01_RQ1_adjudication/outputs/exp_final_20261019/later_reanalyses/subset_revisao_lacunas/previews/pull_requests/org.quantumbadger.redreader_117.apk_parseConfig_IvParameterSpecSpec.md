<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Read IVs from versioned configuration records

**Repository:** `QuantumBadger/RedReader`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `5f26ffaee5d9` |
| Solution revision | `d161ae24db` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `e75ce1b1ebea7fdcbea1dbfc1e355dec768c174b` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 5f26ffaee5d9
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that `parseConfig` decrypted every configuration record with a new all-zero 16-byte IV. The analysis rule requires an IV from a randomized source, so using the same fixed IV did not meet that rule.

I changed `parseConfig` to read the IV from version-1 `[version][IV][ciphertext]` records and validate the envelope before decrypting. I retained an explicit zero-IV path for non-empty, block-aligned legacy ciphertext and reject empty, unsupported, incomplete, and malformed inputs. I also added tests for records carrying distinct IVs and for the legacy format.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`GeneralConfigCiphertextFormatTest.kt`). The project builds with this change (`testDebugUnitTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `src/main/java/org/quantumbadger/redreader/common/General.kt` — `General.parseConfig`

````kotlin
	@JvmStatic
	internal fun parseConfig(b1: ByteArray, b2: ByteArray, action: (String, String) -> Unit) {
		try {
			val cipher = Cipher.getInstance("AES/CBC/PKCS5PADDING")
			val blockSize = cipher.blockSize
			val iv: ByteArray
			val ciphertext: ByteArray

			when (b2.size % blockSize) {
				0 -> {
					// Legacy records contain only AES-CBC ciphertext and used an all-zero IV.
					if (b2.isEmpty()) {
						return
					}
					iv = ByteArray(blockSize)
					ciphertext = b2
				}

				1 -> {
					// Current records are [version][IV][AES-CBC ciphertext].
					val version = b2[0].toInt() and 0xff
					if (version != 1) {
						return
					}

					val ivEnd = 1 + blockSize
					if (b2.size <= ivEnd || (b2.size - ivEnd) % blockSize != 0) {
						return
					}

					iv = b2.copyOfRange(1, ivEnd)
					ciphertext = b2.copyOfRange(ivEnd, b2.size)
				}

				else -> return
			}

			cipher.init(
				Cipher.DECRYPT_MODE,
				SecretKeySpec(b1, "AES"),
				IvParameterSpec(iv)
			)
			val dis = DataInputStream(ByteArrayInputStream(cipher.doFinal(ciphertext)))
			val key = dis.readUTF()
			val value = dis.readUTF()

			action(key, value)

		} catch(_: Exception) {}
	}
````

#### `src/test/java/org/quantumbadger/redreader/test/general/GeneralConfigCiphertextFormatTest.kt` — `GeneralConfigCiphertextFormatTest`

````kotlin
package org.quantumbadger.redreader.common

import java.security.SecureRandom
import javax.crypto.Cipher
import javax.crypto.spec.IvParameterSpec
import javax.crypto.spec.SecretKeySpec
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class GeneralConfigCiphertextFormatTest {

    @Test
    fun currentRecordsDecryptUsingTheirCarriedIvs() {
        val firstIv = freshIv()
        val secondIv = freshIv()
        assertFalse(firstIv.contentEquals(secondIv))

        val firstRecord = currentRecord(firstIv, "first-client\nfirst-secret")
        val secondRecord = currentRecord(secondIv, "second-client\nsecond-secret")

        assertEquals(
            listOf("first-client" to "first-secret"),
            parse(firstRecord)
        )
        assertEquals(
            listOf("second-client" to "second-secret"),
            parse(secondRecord)
        )
    }

    @Test
    fun legacyZeroIvRecordsRemainSupported() {
        val legacyRecord = encrypt(ByteArray(AES_BLOCK_SIZE), "legacy-client\nlegacy-secret")

        assertEquals(
            listOf("legacy-client" to "legacy-secret"),
            parse(legacyRecord)
        )
    }

    @Test
    fun malformedOrUnsupportedCurrentEnvelopesDoNotInvokeTheAction() {
        val iv = freshIv()
        val ciphertext = encrypt(iv, "current-client\ncurrent-secret")
        val malformedRecords = listOf(
            ByteArray(0),
            byteArrayOf(2) + iv + ciphertext,
            byteArrayOf(CURRENT_VERSION) + ByteArray(AES_BLOCK_SIZE - 1),
            byteArrayOf(CURRENT_VERSION) + iv,
            byteArrayOf(CURRENT_VERSION) + iv + byteArrayOf(0)
        )

        malformedRecords.forEachIndexed { index, record ->
            assertTrue("malformed record $index invoked the action", parse(record).isEmpty())
        }
    }

    private fun parse(record: ByteArray): List<Pair<String, String>> {
        val values = mutableListOf<Pair<String, String>>()
        General.parseConfig(KEY, record) { first, second ->
            values += first to second
        }
        return values
    }

    private fun currentRecord(iv: ByteArray, plaintext: String): ByteArray {
        return byteArrayOf(CURRENT_VERSION) + iv + encrypt(iv, plaintext)
    }

    private fun encrypt(iv: ByteArray, plaintext: String): ByteArray {
        val cipher = Cipher.getInstance(CIPHER_TRANSFORMATION)
        cipher.init(Cipher.ENCRYPT_MODE, SecretKeySpec(KEY, "AES"), IvParameterSpec(iv))
        return cipher.doFinal(plaintext.toByteArray(Charsets.UTF_8))
    }

    private fun freshIv(): ByteArray {
        return ByteArray(AES_BLOCK_SIZE).also(SECURE_RANDOM::nextBytes)
    }

    private companion object {
        private const val AES_BLOCK_SIZE = 16
        private const val CURRENT_VERSION: Byte = 1
        private const val CIPHER_TRANSFORMATION = "AES/CBC/PKCS5Padding"

        private val SECURE_RANDOM = SecureRandom()
        private val KEY = byteArrayOf(
            0x00, 0x01, 0x02, 0x03,
            0x04, 0x05, 0x06, 0x07,
            0x08, 0x09, 0x0a, 0x0b,
            0x0c, 0x0d, 0x0e, 0x0f
        )
    }
}
````

#### `src/test/java/org/quantumbadger/redreader/test/general/GeneralConfigCiphertextFormatTest.kt` — `GeneralConfigCiphertextFormatTest imports`

````kotlin
import java.io.ByteArrayOutputStream
import java.io.DataOutputStream
import java.security.SecureRandom
````

#### `src/test/java/org/quantumbadger/redreader/test/general/GeneralConfigCiphertextFormatTest.kt` — `GeneralConfigCiphertextFormatTest.encrypt`

````kotlin
    private fun encrypt(iv: ByteArray, plaintext: String): ByteArray {
        val encodedPlaintext = ByteArrayOutputStream().use { bytes ->
            DataOutputStream(bytes).use { output ->
                output.writeUTF(plaintext.substringBefore('\n'))
                output.writeUTF(plaintext.substringAfter('\n'))
            }
            bytes.toByteArray()
        }
        val cipher = Cipher.getInstance(CIPHER_TRANSFORMATION)
        cipher.init(Cipher.ENCRYPT_MODE, SecretKeySpec(KEY, "AES"), IvParameterSpec(iv))
        return cipher.doFinal(encodedPlaintext)
    }
````

### Unified diff

````diff
diff --git a/src/main/java/org/quantumbadger/redreader/common/General.kt b/src/main/java/org/quantumbadger/redreader/common/General.kt
index 80fe8f0..17a8947 100644
--- a/src/main/java/org/quantumbadger/redreader/common/General.kt
+++ b/src/main/java/org/quantumbadger/redreader/common/General.kt
@@ -866,15 +866,49 @@ object General {
         view.layoutParams = layoutParams
     }
 
-	private fun parseConfig(b1: ByteArray, b2: ByteArray, action: (String, String) -> Unit) {
+	@JvmStatic
+	internal fun parseConfig(b1: ByteArray, b2: ByteArray, action: (String, String) -> Unit) {
 		try {
 			val cipher = Cipher.getInstance("AES/CBC/PKCS5PADDING")
+			val blockSize = cipher.blockSize
+			val iv: ByteArray
+			val ciphertext: ByteArray
+
+			when (b2.size % blockSize) {
+				0 -> {
+					// Legacy records contain only AES-CBC ciphertext and used an all-zero IV.
+					if (b2.isEmpty()) {
+						return
+					}
+					iv = ByteArray(blockSize)
+					ciphertext = b2
+				}
+
+				1 -> {
+					// Current records are [version][IV][AES-CBC ciphertext].
+					val version = b2[0].toInt() and 0xff
+					if (version != 1) {
+						return
+					}
+
+					val ivEnd = 1 + blockSize
+					if (b2.size <= ivEnd || (b2.size - ivEnd) % blockSize != 0) {
+						return
+					}
+
+					iv = b2.copyOfRange(1, ivEnd)
+					ciphertext = b2.copyOfRange(ivEnd, b2.size)
+				}
+
+				else -> return
+			}
+
 			cipher.init(
 				Cipher.DECRYPT_MODE,
 				SecretKeySpec(b1, "AES"),
-				IvParameterSpec(ByteArray(16))
+				IvParameterSpec(iv)
 			)
-			val dis = DataInputStream(ByteArrayInputStream(cipher.doFinal(b2)))
+			val dis = DataInputStream(ByteArrayInputStream(cipher.doFinal(ciphertext)))
 			val key = dis.readUTF()
 			val value = dis.readUTF()
 
diff --git a/src/test/java/org/quantumbadger/redreader/test/general/GeneralConfigCiphertextFormatTest.kt b/src/test/java/org/quantumbadger/redreader/test/general/GeneralConfigCiphertextFormatTest.kt
new file mode 100644
index 0000000..aac6f8e
--- /dev/null
+++ b/src/test/java/org/quantumbadger/redreader/test/general/GeneralConfigCiphertextFormatTest.kt
@@ -0,0 +1,104 @@
+package org.quantumbadger.redreader.common
+
+import java.io.ByteArrayOutputStream
+import java.io.DataOutputStream
+import java.security.SecureRandom
+import javax.crypto.Cipher
+import javax.crypto.spec.IvParameterSpec
+import javax.crypto.spec.SecretKeySpec
+import org.junit.Assert.assertEquals
+import org.junit.Assert.assertFalse
+import org.junit.Assert.assertTrue
+import org.junit.Test
+
+class GeneralConfigCiphertextFormatTest {
+
+    @Test
+    fun currentRecordsDecryptUsingTheirCarriedIvs() {
+        val firstIv = freshIv()
+        val secondIv = freshIv()
+        assertFalse(firstIv.contentEquals(secondIv))
+
+        val firstRecord = currentRecord(firstIv, "first-client\nfirst-secret")
+        val secondRecord = currentRecord(secondIv, "second-client\nsecond-secret")
+
+        assertEquals(
+            listOf("first-client" to "first-secret"),
+            parse(firstRecord)
+        )
+        assertEquals(
+            listOf("second-client" to "second-secret"),
+            parse(secondRecord)
+        )
+    }
+
+    @Test
+    fun legacyZeroIvRecordsRemainSupported() {
+        val legacyRecord = encrypt(ByteArray(AES_BLOCK_SIZE), "legacy-client\nlegacy-secret")
+
+        assertEquals(
+            listOf("legacy-client" to "legacy-secret"),
+            parse(legacyRecord)
+        )
+    }
+
+    @Test
+    fun malformedOrUnsupportedCurrentEnvelopesDoNotInvokeTheAction() {
+        val iv = freshIv()
+        val ciphertext = encrypt(iv, "current-client\ncurrent-secret")
+        val malformedRecords = listOf(
+            ByteArray(0),
+            byteArrayOf(2) + iv + ciphertext,
+            byteArrayOf(CURRENT_VERSION) + ByteArray(AES_BLOCK_SIZE - 1),
+            byteArrayOf(CURRENT_VERSION) + iv,
+            byteArrayOf(CURRENT_VERSION) + iv + byteArrayOf(0)
+        )
+
+        malformedRecords.forEachIndexed { index, record ->
+            assertTrue("malformed record $index invoked the action", parse(record).isEmpty())
+        }
+    }
+
+    private fun parse(record: ByteArray): List<Pair<String, String>> {
+        val values = mutableListOf<Pair<String, String>>()
+        General.parseConfig(KEY, record) { first, second ->
+            values += first to second
+        }
+        return values
+    }
+
+    private fun currentRecord(iv: ByteArray, plaintext: String): ByteArray {
+        return byteArrayOf(CURRENT_VERSION) + iv + encrypt(iv, plaintext)
+    }
+
+    private fun encrypt(iv: ByteArray, plaintext: String): ByteArray {
+        val encodedPlaintext = ByteArrayOutputStream().use { bytes ->
+            DataOutputStream(bytes).use { output ->
+                output.writeUTF(plaintext.substringBefore('\n'))
+                output.writeUTF(plaintext.substringAfter('\n'))
+            }
+            bytes.toByteArray()
+        }
+        val cipher = Cipher.getInstance(CIPHER_TRANSFORMATION)
+        cipher.init(Cipher.ENCRYPT_MODE, SecretKeySpec(KEY, "AES"), IvParameterSpec(iv))
+        return cipher.doFinal(encodedPlaintext)
+    }
+
+    private fun freshIv(): ByteArray {
+        return ByteArray(AES_BLOCK_SIZE).also(SECURE_RANDOM::nextBytes)
+    }
+
+    private companion object {
+        private const val AES_BLOCK_SIZE = 16
+        private const val CURRENT_VERSION: Byte = 1
+        private const val CIPHER_TRANSFORMATION = "AES/CBC/PKCS5Padding"
+
+        private val SECURE_RANDOM = SecureRandom()
+        private val KEY = byteArrayOf(
+            0x00, 0x01, 0x02, 0x03,
+            0x04, 0x05, 0x06, 0x07,
+            0x08, 0x09, 0x0a, 0x0b,
+            0x0c, 0x0d, 0x0e, 0x0f
+        )
+    }
+}
````
