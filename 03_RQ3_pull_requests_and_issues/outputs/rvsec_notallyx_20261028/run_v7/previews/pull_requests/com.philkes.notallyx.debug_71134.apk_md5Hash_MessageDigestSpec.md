<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 for export hash verification

**Repository:** `Crustack/NotallyX`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `fff072cb8953` |
| Solution revision | `748164c488` |
| Preview status | `READY_FOR_PUBLICATION` |
| Manual review required | `no` |
| Auto-apply allowed | `yes` |
| Publication allowed by analysis | `yes` |
| Build validation | `success` |
| Commit | `7841ba4ec4f3797c9b85725daa3ef4dc908554fb` |

This artifact is marked ready for publication.

---

Affects `IOExtensionsKt.md5Hash` in `app/src/main/java/com/philkes/notallyx/utils/IOExtensions.kt`.

Today, export verification hashes the source ZIP and reopened URI before comparing their bytes. I found these helpers used MD5, while the MessageDigest analysis rule accepts SHA-256, SHA-384, SHA-512, SHA256, SHA384, and SHA512.

I changed the Context, File, and InputStream helpers to `sha256Hash` using SHA-256 and updated the export verification references, names, and messages. The streaming, null handling, retry flow, and byte comparison remain unchanged. I added tests confirming identical content produces equal digests and modified content produces different digests.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`IOExtensionsTest.kt`). The project builds with this change (`:app:testDebugUnitTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/philkes/notallyx/utils/IOExtensions.kt` — `InputStream.md5Hash, File.md5Hash, Context.md5Hash`

````kotlin
fun Context.sha256Hash(uri: Uri): ByteArray? {
    return contentResolver.openInputStream(uri)?.sha256Hash()
}

fun File.sha256Hash(): ByteArray {
    return inputStream().sha256Hash()
}

fun InputStream.sha256Hash(): ByteArray {
    val digest = MessageDigest.getInstance("SHA-256")
    use { fis ->
        val buffer = ByteArray(BUFFER_SIZE / 2)
        var bytes = fis.read(buffer)
        while (bytes != -1) {
            digest.update(buffer, 0, bytes)
            bytes = fis.read(buffer)
        }
    }
    return digest.digest()
}
````

#### `app/src/main/java/com/philkes/notallyx/utils/backup/ExportExtensions.kt` — `export verification digest import`

````kotlin
import com.philkes.notallyx.utils.sha256Hash
````

#### `app/src/main/java/com/philkes/notallyx/utils/backup/ExportExtensions.kt` — `export verification digest comparison`

````kotlin
        // Guard against null/IO issues when immediately reopening fileUri via SAF
        val sourceSha256 = runCatching { zipFile.file.sha256Hash() }.getOrNull()
        val targetSha256 = runCatching { sha256Hash(fileUri) }.getOrNull()
        if (
            sourceSha256 == null ||
                targetSha256 == null ||
                !targetSha256.contentEquals(sourceSha256)
        ) {
            log(TAG, stackTrace = "Exported zipFile '$fileUri' has wrong SHA-256 hash!")
            if (retryOnFail) {
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                    try {
                        contentResolver.delete(fileUri, null)
                    } catch (e: Exception) {
                        log(TAG, msg = "Deleting $fileUri failed", throwable = e)
                    }
                }
                zipFile.file.delete()
                log(TAG, stackTrace = "Retrying to export ZIP to $fileUri...")
                return exportAsZip(fileUri, compress, password, backupProgress, false)
            } else {
                throw IOException(
                    "exportAsZip failed because created '$fileUri' has wrong or unverifiable SHA-256 hash!"
                )
            }
        }
````

#### `app/src/test/kotlin/com/philkes/notallyx/utils/IOExtensionsTest.kt` — `sha256Hash discriminator behavior`

````kotlin
package com.philkes.notallyx.utils

import java.io.ByteArrayInputStream
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertFalse
import org.junit.Test

class IOExtensionsTest {
    @Test
    fun `sha256Hash returns equal digest bytes for identical content`() {
        val content = "unchanged export content".toByteArray()

        val originalDigest = ByteArrayInputStream(content).sha256Hash()
        val copiedDigest = ByteArrayInputStream(content.copyOf()).sha256Hash()

        assertArrayEquals(originalDigest, copiedDigest)
    }

    @Test
    fun `sha256Hash returns different digest bytes for modified content`() {
        val originalDigest = ByteArrayInputStream("original export content".toByteArray()).sha256Hash()
        val modifiedDigest = ByteArrayInputStream("modified export content".toByteArray()).sha256Hash()

        assertFalse(originalDigest.contentEquals(modifiedDigest))
    }
}
````

#### `app/src/main/java/com/philkes/notallyx/utils/backup/ExportExtensions.kt` — `ContextWrapper.writeFileVerified`

````kotlin
    val targetSha256 = runCatching { sha256Hash(target) }.getOrNull()
    if (targetSha256 == null || !targetSha256.contentEquals(source.sha256Hash())) {
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/philkes/notallyx/utils/IOExtensions.kt b/app/src/main/java/com/philkes/notallyx/utils/IOExtensions.kt
index 9ef5697..1c6ff29 100644
--- a/app/src/main/java/com/philkes/notallyx/utils/IOExtensions.kt
+++ b/app/src/main/java/com/philkes/notallyx/utils/IOExtensions.kt
@@ -561,16 +561,16 @@ private fun ZipFile.verifyEncryptedArchive() {
     }
 }
 
-fun Context.md5Hash(uri: Uri): ByteArray? {
-    return contentResolver.openInputStream(uri)?.md5Hash()
+fun Context.sha256Hash(uri: Uri): ByteArray? {
+    return contentResolver.openInputStream(uri)?.sha256Hash()
 }
 
-fun File.md5Hash(): ByteArray {
-    return inputStream().md5Hash()
+fun File.sha256Hash(): ByteArray {
+    return inputStream().sha256Hash()
 }
 
-fun InputStream.md5Hash(): ByteArray {
-    val digest = MessageDigest.getInstance("MD5")
+fun InputStream.sha256Hash(): ByteArray {
+    val digest = MessageDigest.getInstance("SHA-256")
     use { fis ->
         val buffer = ByteArray(BUFFER_SIZE / 2)
         var bytes = fis.read(buffer)
diff --git a/app/src/main/java/com/philkes/notallyx/utils/backup/ExportExtensions.kt b/app/src/main/java/com/philkes/notallyx/utils/backup/ExportExtensions.kt
index de2bf92..7f4312f 100644
--- a/app/src/main/java/com/philkes/notallyx/utils/backup/ExportExtensions.kt
+++ b/app/src/main/java/com/philkes/notallyx/utils/backup/ExportExtensions.kt
@@ -68,7 +68,7 @@ import com.philkes.notallyx.utils.getLogFileUri
 import com.philkes.notallyx.utils.keepOnlyNewest
 import com.philkes.notallyx.utils.listZipFiles
 import com.philkes.notallyx.utils.log
-import com.philkes.notallyx.utils.md5Hash
+import com.philkes.notallyx.utils.sha256Hash
 import com.philkes.notallyx.utils.resolveAttachmentFile
 import com.philkes.notallyx.utils.security.decryptDatabase
 import com.philkes.notallyx.utils.security.getInitializedCipherForDecryption
@@ -465,8 +465,8 @@ private fun ContextWrapper.writeFileVerified(source: File, target: Uri) {
         FileInputStream(source).use { input -> input.copyToLarge(out) }
         out.flush()
     }
-    val targetMd5 = runCatching { md5Hash(target) }.getOrNull()
-    if (targetMd5 == null || !targetMd5.contentEquals(source.md5Hash())) {
+    val targetSha256 = runCatching { sha256Hash(target) }.getOrNull()
+    if (targetSha256 == null || !targetSha256.contentEquals(source.sha256Hash())) {
         throw IOException("Writing '$target' failed, its content does not match '${source.name}'")
     }
 }
@@ -703,10 +703,14 @@ suspend fun ContextWrapper.exportAsZip(
             }
         }
         // Guard against null/IO issues when immediately reopening fileUri via SAF
-        val sourceMd5 = runCatching { zipFile.file.md5Hash() }.getOrNull()
-        val targetMd5 = runCatching { md5Hash(fileUri) }.getOrNull()
-        if (sourceMd5 == null || targetMd5 == null || !targetMd5.contentEquals(sourceMd5)) {
-            log(TAG, stackTrace = "Exported zipFile '$fileUri' has wrong MD5 hash!")
+        val sourceSha256 = runCatching { zipFile.file.sha256Hash() }.getOrNull()
+        val targetSha256 = runCatching { sha256Hash(fileUri) }.getOrNull()
+        if (
+            sourceSha256 == null ||
+                targetSha256 == null ||
+                !targetSha256.contentEquals(sourceSha256)
+        ) {
+            log(TAG, stackTrace = "Exported zipFile '$fileUri' has wrong SHA-256 hash!")
             if (retryOnFail) {
                 if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                     try {
@@ -720,7 +724,7 @@ suspend fun ContextWrapper.exportAsZip(
                 return exportAsZip(fileUri, compress, password, backupProgress, false)
             } else {
                 throw IOException(
-                    "exportAsZip failed because created '$fileUri' has wrong or unverifiable MD5 hash!"
+                    "exportAsZip failed because created '$fileUri' has wrong or unverifiable SHA-256 hash!"
                 )
             }
         }
diff --git a/app/src/test/kotlin/com/philkes/notallyx/utils/IOExtensionsTest.kt b/app/src/test/kotlin/com/philkes/notallyx/utils/IOExtensionsTest.kt
new file mode 100644
index 0000000..e42cbcb
--- /dev/null
+++ b/app/src/test/kotlin/com/philkes/notallyx/utils/IOExtensionsTest.kt
@@ -0,0 +1,26 @@
+package com.philkes.notallyx.utils
+
+import java.io.ByteArrayInputStream
+import org.junit.Assert.assertArrayEquals
+import org.junit.Assert.assertFalse
+import org.junit.Test
+
+class IOExtensionsTest {
+    @Test
+    fun `sha256Hash returns equal digest bytes for identical content`() {
+        val content = "unchanged export content".toByteArray()
+
+        val originalDigest = ByteArrayInputStream(content).sha256Hash()
+        val copiedDigest = ByteArrayInputStream(content.copyOf()).sha256Hash()
+
+        assertArrayEquals(originalDigest, copiedDigest)
+    }
+
+    @Test
+    fun `sha256Hash returns different digest bytes for modified content`() {
+        val originalDigest = ByteArrayInputStream("original export content".toByteArray()).sha256Hash()
+        val modifiedDigest = ByteArrayInputStream("modified export content".toByteArray()).sha256Hash()
+
+        assertFalse(originalDigest.contentEquals(modifiedDigest))
+    }
+}
````
