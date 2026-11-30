<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 for disk cache keys

**Repository:** `idunnololz/summit`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `554ed6e23b16` |
| Solution revision | `5977938e95` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success_app_module_only` |
| Commit | `33acb75a5501beab89838becf21052d00551f30f` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 554ed6e23b16
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `SimpleDiskCache.md5` in `app/src/main/java/com/idunnololz/summit/cache/SimpleDiskCache.kt`.

`SimpleDiskCache` currently derives internal cache keys with MD5. The digest API does not accept MD5 when creating the digest, so the existing update and digest calls cannot follow its required call sequence.

I renamed the helper to `sha256` and changed its sole caller to use it. The implementation keeps the existing UTF-8 conversion, update/digest flow, and exception handling while creating a SHA-256 digest instead. Internal cache-key values will change, but the code now uses an accepted digest algorithm.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `MessageDigestSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] The patched module compiles successfully (`:app:compileDefaultDebugSources`); the full multi-module build was not completed in this environment

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/idunnololz/summit/cache/SimpleDiskCache.kt` — `SimpleDiskCache.toInternalKey`

````kotlin
  private fun toInternalKey(key: String): String = sha256(key)
````

#### `app/src/main/java/com/idunnololz/summit/cache/SimpleDiskCache.kt` — `SimpleDiskCache.md5`

````kotlin
  private fun sha256(s: String): String {
    try {
      val m = MessageDigest.getInstance("SHA-256")
      m.update(s.toByteArray(charset("UTF-8")))
      val digest = m.digest()
      val bigInt = BigInteger(1, digest)
      return bigInt.toString(16)
    } catch (e: NoSuchAlgorithmException) {
      throw AssertionError()
    } catch (e: UnsupportedEncodingException) {
      throw AssertionError()
    }
  }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/idunnololz/summit/cache/SimpleDiskCache.kt b/app/src/main/java/com/idunnololz/summit/cache/SimpleDiskCache.kt
index 79fa940..e8dcea0 100644
--- a/app/src/main/java/com/idunnololz/summit/cache/SimpleDiskCache.kt
+++ b/app/src/main/java/com/idunnololz/summit/cache/SimpleDiskCache.kt
@@ -215,11 +215,11 @@ class SimpleDiskCache(
     }
   }
 
-  private fun toInternalKey(key: String): String = md5(key)
+  private fun toInternalKey(key: String): String = sha256(key)
 
-  private fun md5(s: String): String {
+  private fun sha256(s: String): String {
     try {
-      val m = MessageDigest.getInstance("MD5")
+      val m = MessageDigest.getInstance("SHA-256")
       m.update(s.toByteArray(charset("UTF-8")))
       val digest = m.digest()
       val bigInt = BigInteger(1, digest)
````
