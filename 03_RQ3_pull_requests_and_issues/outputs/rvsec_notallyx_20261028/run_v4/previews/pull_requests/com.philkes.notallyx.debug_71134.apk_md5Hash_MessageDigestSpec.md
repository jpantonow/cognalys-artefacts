<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Replace MD5 hashing with SHA-256

**Repository:** `Crustack/NotallyX`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `fff072cb8953` |
| Solution revision | `c633ccfd04` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `no` |
| Auto-apply allowed | `yes` |
| Publication allowed by analysis | `yes` |
| Build validation | `failed` |
| Commit | `missing` |

This artifact is not currently publishable. Check the status and validation fields above before proceeding.

---

Today, `md5Hash` computes MD5 digests for `Context`, `File`, and `InputStream`. The `MessageDigestSpec` usage rule accepts SHA-256, SHA-384, SHA-512, SHA256, SHA384, and SHA512; MD5 is not accepted.

I replaced the MD5 implementation with SHA-256 and renamed the full overload family to `sha256Hash` so the API names match the digest produced. I kept the existing streaming and delegation flow, and added ZIP regression tests confirming unchanged reopened bytes retain the same digest while modified bytes produce a different one.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`ExportExtensionsTest.kt`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/philkes/notallyx/utils/IOExtensions.kt` — `InputStream.md5Hash, Context.md5Hash, File.md5Hash`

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

#### `app/src/test/kotlin/com/philkes/notallyx/utils/backup/ExportExtensionsTest.kt` — `ExportExtensionsTest`

````kotlin
package com.philkes.notallyx.utils.backup

import com.philkes.notallyx.utils.sha256Hash
import java.io.File
import java.util.zip.ZipEntry
import java.util.zip.ZipFile
import java.util.zip.ZipOutputStream
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertFalse
import org.junit.Test

class ExportExtensionsTest {

    @Test
    fun reopenedUnmodifiedZipHasMatchingDigest() {
        val zipFile = File.createTempFile("export-", ".zip")
        val contents = "unchanged export".encodeToByteArray()

        try {
            writeZip(zipFile, contents)
            val sourceDigest = zipFile.sha256Hash()

            assertArrayEquals(contents, readZipEntry(zipFile))
            val reopenedDigest = zipFile.inputStream().use { inputStream -> inputStream.sha256Hash() }

            assertArrayEquals(sourceDigest, reopenedDigest)
        } finally {
            zipFile.delete()
        }
    }

    @Test
    fun reopenedZipWithModifiedBytesHasNonMatchingDigest() {
        val zipFile = File.createTempFile("export-", ".zip")
        val originalContents = "original export".encodeToByteArray()
        val modifiedContents = "modified export".encodeToByteArray()

        try {
            writeZip(zipFile, originalContents)
            val sourceDigest = zipFile.sha256Hash()

            writeZip(zipFile, modifiedContents)

            assertArrayEquals(modifiedContents, readZipEntry(zipFile))
            val reopenedDigest = zipFile.inputStream().use { inputStream -> inputStream.sha256Hash() }

            assertFalse(sourceDigest.contentEquals(reopenedDigest))
        } finally {
            zipFile.delete()
        }
    }

    private fun writeZip(zipFile: File, contents: ByteArray) {
        ZipOutputStream(zipFile.outputStream()).use { outputStream ->
            outputStream.putNextEntry(ZipEntry("note.txt"))
            outputStream.write(contents)
            outputStream.closeEntry()
        }
    }

    private fun readZipEntry(zipFile: File): ByteArray =
        ZipFile(zipFile).use { archive ->
            archive.getInputStream(archive.getEntry("note.txt")).use { inputStream ->
                inputStream.readBytes()
            }
        }
}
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
````
