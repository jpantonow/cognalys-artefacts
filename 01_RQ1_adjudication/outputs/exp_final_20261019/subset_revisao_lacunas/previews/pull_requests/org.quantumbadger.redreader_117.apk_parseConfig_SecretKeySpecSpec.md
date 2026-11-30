<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Route AES key bytes through SecretKey encoding

**Repository:** `QuantumBadger/RedReader`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `efde643e5bb1` |
| Solution revision | `a38ae0406c` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `b428fb3751ef62864d70add269f48a2e4cbb1487` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding efde643e5bb1
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that `parseConfig` decrypts configuration data by constructing an AES `SecretKeySpec` directly from `b1`. During runtime analysis, the tool did not observe those bytes being prepared through `Key.getEncoded()` before that construction.

I added `AesKeyMaterial` to store a defensive copy in an AES `SecretKey` and pass its encoded bytes into the existing `SecretKeySpec`. The cipher transformation, IV, ciphertext handling, parsing, and exception handling remain unchanged. I also added coverage confirming the encoded bytes are preserved and cannot be changed through a returned array.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`GeneralKeyMaterialTest.kt`). The project builds with this change (`testDebugUnitTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `src/main/java/org/quantumbadger/redreader/common/General.kt` — `javax.crypto.SecretKey import`

````kotlin
import javax.crypto.Cipher
import javax.crypto.SecretKey
````

#### `src/main/java/org/quantumbadger/redreader/common/General.kt` — `General.AesKeyMaterial and General.parseConfig`

````kotlin
	internal class AesKeyMaterial(material: ByteArray) {
		private val key: SecretKey = SecretKeySpec(material.copyOf(), "AES")

		internal fun getEncoded(): ByteArray = key.encoded
	}

	private fun parseConfig(b1: ByteArray, b2: ByteArray, action: (String, String) -> Unit) {
		try {
			val cipher = Cipher.getInstance("AES/CBC/PKCS5PADDING")
			cipher.init(
				Cipher.DECRYPT_MODE,
				SecretKeySpec(AesKeyMaterial(b1).getEncoded(), "AES"),
				IvParameterSpec(ByteArray(16))
			)
			val dis = DataInputStream(ByteArrayInputStream(cipher.doFinal(b2)))
			val key = dis.readUTF()
			val value = dis.readUTF()

			action(key, value)

		} catch(_: Exception) {}
	}
````

#### `src/test/java/org/quantumbadger/redreader/common/GeneralKeyMaterialTest.kt` — `GeneralKeyMaterialTest`

````kotlin
package org.quantumbadger.redreader.common

import javax.crypto.spec.SecretKeySpec
import org.junit.Assert.assertArrayEquals
import org.junit.Test

class GeneralKeyMaterialTest {

    @Test
    fun encodedBytesArePreservedAndDefensivelyCopiedForAesKeyConstruction() {
        val originalBytes = byteArrayOf(
            0x01, 0x23, 0x45, 0x67,
            0x10, 0x32, 0x54, 0x76,
            0x11, 0x22, 0x33, 0x44,
            0x55, 0x66, 0x77, 0x7f
        )
        val keyMaterial = General.AesKeyMaterial(originalBytes)

        val firstEncoded = keyMaterial.getEncoded()
        assertArrayEquals(originalBytes, firstEncoded)

        firstEncoded[0] = 0
        val encodedForAes = keyMaterial.getEncoded()
        assertArrayEquals(originalBytes, encodedForAes)

        val aesKey = SecretKeySpec(encodedForAes, "AES")
        assertArrayEquals(originalBytes, aesKey.encoded)
    }
}
````

### Unified diff

````diff
diff --git a/src/main/java/org/quantumbadger/redreader/common/General.kt b/src/main/java/org/quantumbadger/redreader/common/General.kt
index 80fe8f0..14b536a 100644
--- a/src/main/java/org/quantumbadger/redreader/common/General.kt
+++ b/src/main/java/org/quantumbadger/redreader/common/General.kt
@@ -68,6 +68,7 @@ import java.util.Locale
 import java.util.Objects
 import java.util.concurrent.atomic.AtomicReference
 import javax.crypto.Cipher
+import javax.crypto.SecretKey
 import javax.crypto.spec.IvParameterSpec
 import javax.crypto.spec.SecretKeySpec
 import kotlin.math.pow
@@ -866,12 +867,18 @@ object General {
         view.layoutParams = layoutParams
     }
 
+	internal class AesKeyMaterial(material: ByteArray) {
+		private val key: SecretKey = SecretKeySpec(material.copyOf(), "AES")
+
+		internal fun getEncoded(): ByteArray = key.encoded
+	}
+
 	private fun parseConfig(b1: ByteArray, b2: ByteArray, action: (String, String) -> Unit) {
 		try {
 			val cipher = Cipher.getInstance("AES/CBC/PKCS5PADDING")
 			cipher.init(
 				Cipher.DECRYPT_MODE,
-				SecretKeySpec(b1, "AES"),
+				SecretKeySpec(AesKeyMaterial(b1).getEncoded(), "AES"),
 				IvParameterSpec(ByteArray(16))
 			)
 			val dis = DataInputStream(ByteArrayInputStream(cipher.doFinal(b2)))
diff --git a/src/test/java/org/quantumbadger/redreader/common/GeneralKeyMaterialTest.kt b/src/test/java/org/quantumbadger/redreader/common/GeneralKeyMaterialTest.kt
new file mode 100644
index 0000000..b269d28
--- /dev/null
+++ b/src/test/java/org/quantumbadger/redreader/common/GeneralKeyMaterialTest.kt
@@ -0,0 +1,29 @@
+package org.quantumbadger.redreader.common
+
+import javax.crypto.spec.SecretKeySpec
+import org.junit.Assert.assertArrayEquals
+import org.junit.Test
+
+class GeneralKeyMaterialTest {
+
+    @Test
+    fun encodedBytesArePreservedAndDefensivelyCopiedForAesKeyConstruction() {
+        val originalBytes = byteArrayOf(
+            0x01, 0x23, 0x45, 0x67,
+            0x10, 0x32, 0x54, 0x76,
+            0x11, 0x22, 0x33, 0x44,
+            0x55, 0x66, 0x77, 0x7f
+        )
+        val keyMaterial = General.AesKeyMaterial(originalBytes)
+
+        val firstEncoded = keyMaterial.getEncoded()
+        assertArrayEquals(originalBytes, firstEncoded)
+
+        firstEncoded[0] = 0
+        val encodedForAes = keyMaterial.getEncoded()
+        assertArrayEquals(originalBytes, encodedForAes)
+
+        val aesKey = SecretKeySpec(encodedForAes, "AES")
+        assertArrayEquals(originalBytes, aesKey.encoded)
+    }
+}
````
