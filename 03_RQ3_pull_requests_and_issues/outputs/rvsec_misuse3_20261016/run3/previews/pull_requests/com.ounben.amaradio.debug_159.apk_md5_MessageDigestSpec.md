<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 for cache file names

**Repository:** `ounben/AMARadio`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `06ff0c1fc96c` |
| Solution revision | `27fc2a7bff` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `1c6fbabfe041276c63f1bc6ec751a53ef4129b22` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 06ff0c1fc96c
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `Utils.md5` in `app/src/main/kotlin/com/ounben/amaradio/Utils.kt`.

I found that the cache read and write helpers derive cache file names from each cache key using MD5. That algorithm is not accepted here, which allows only SHA-256, SHA-384, or SHA-512.

I replaced the MD5 derivation with SHA-256 directly in both cache helpers and removed the unused MD5-named helper. The public API, IO dispatcher, cache-age handling, and exception handling remain unchanged, and reads and writes use the same SHA-256 hexadecimal filename derivation.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `MessageDigestSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`:app:assembleFossDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/kotlin/com/ounben/amaradio/Utils.kt` — `Utils.String.md5`

````kotlin
// Deleted: Utils.String.md5
````

#### `app/src/main/kotlin/com/ounben/amaradio/Utils.kt` — `Utils.getCacheFile`

````kotlin
    @JvmStatic
    suspend fun getCacheFile(ctx: Context, cacheKey: String): String? = withContext(Dispatchers.IO) {
        try {
            val bytes = MessageDigest.getInstance("SHA-256").digest(cacheKey.toByteArray())
            val fileName = "cache_" + bytes.joinToString("") { "%02x".format(it) }
            val file = File(ctx.cacheDir, fileName)
            if (!file.exists()) return@withContext null

            val millis = System.currentTimeMillis() - file.lastModified()
            val hours = millis / (1000 * 60 * 60)

            if (hours < 48) {
                val content = file.readText(Charsets.UTF_8)
                if (isDebug) Log.d("UTIL", "Used cache for: $cacheKey")
                return@withContext content
            } else {
                if (isDebug) Log.d("UTIL", "Cache too old for: $cacheKey")
                file.delete()
            }
        } catch (e: Exception) {
            Log.e("UTIL", "Error reading cache", e)
        }
        null
    }
````

#### `app/src/main/kotlin/com/ounben/amaradio/Utils.kt` — `Utils.writeFileCache`

````kotlin
    @JvmStatic
    suspend fun writeFileCache(ctx: Context, cacheKey: String, content: String) = withContext(Dispatchers.IO) {
        try {
            val bytes = MessageDigest.getInstance("SHA-256").digest(cacheKey.toByteArray())
            val fileName = "cache_" + bytes.joinToString("") { "%02x".format(it) }
            val file = File(ctx.cacheDir, fileName)
            file.writeText(content, Charsets.UTF_8)
            if (isDebug) Log.d("UTIL", "Wrote cache file for: $cacheKey")
        } catch (e: Exception) {
            Log.e("UTIL", "Error writing cache", e)
        }
    }
````

### Unified diff

````diff
diff --git a/app/src/main/kotlin/com/ounben/amaradio/Utils.kt b/app/src/main/kotlin/com/ounben/amaradio/Utils.kt
index 579750a..185fe52 100644
--- a/app/src/main/kotlin/com/ounben/amaradio/Utils.kt
+++ b/app/src/main/kotlin/com/ounben/amaradio/Utils.kt
@@ -101,18 +101,16 @@ object Utils {
         }
     }
 
-    private fun String.md5(): String {
-        val bytes = MessageDigest.getInstance("MD5").digest(this.toByteArray())
-        return bytes.joinToString("") { "%02x".format(it) }
-    }
+
 
     @JvmStatic
     suspend fun getCacheFile(ctx: Context, cacheKey: String): String? = withContext(Dispatchers.IO) {
         try {
-            val fileName = "cache_" + cacheKey.md5()
+            val bytes = MessageDigest.getInstance("SHA-256").digest(cacheKey.toByteArray())
+            val fileName = "cache_" + bytes.joinToString("") { "%02x".format(it) }
             val file = File(ctx.cacheDir, fileName)
             if (!file.exists()) return@withContext null
-            
+
             val millis = System.currentTimeMillis() - file.lastModified()
             val hours = millis / (1000 * 60 * 60)
 
@@ -133,7 +131,8 @@ object Utils {
     @JvmStatic
     suspend fun writeFileCache(ctx: Context, cacheKey: String, content: String) = withContext(Dispatchers.IO) {
         try {
-            val fileName = "cache_" + cacheKey.md5()
+            val bytes = MessageDigest.getInstance("SHA-256").digest(cacheKey.toByteArray())
+            val fileName = "cache_" + bytes.joinToString("") { "%02x".format(it) }
             val file = File(ctx.cacheDir, fileName)
             file.writeText(content, Charsets.UTF_8)
             if (isDebug) Log.d("UTIL", "Wrote cache file for: $cacheKey")
````
