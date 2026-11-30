<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Fix scrub

**Repository:** `binwiederhier/ntfy-android`  
**Type:** Pull request

---

## Analysis context

| Property | Value |
|---|---|
| Method | `scrub` |
| Class | `io.heckel.ntfy.util.Log` |
| File | `app/src/main/java/io/heckel/ntfy/util/Log.kt` |
| Specification | `Collections_SynchronizedMap` |
| Analysis tool | `ape` |

## Proposed change

Kotlin’s one-argument `Map.forEach` traverses the map’s entries, which requires synchronizing on the exact map returned by `Collections.synchronizedMap`. Synchronizing on `scrubTerms` preserves the existing map implementation, mutation behavior, replacement ordering, nullable-input handling, and all call-site contracts while coordinating traversal with wrapper-mediated writes.

## Compatibility note

This change updates an identifier used only for derived, regenerable cache entries. Existing entries created with the previous identifier may become cache misses and be regenerated. The change is not intended to invalidate user-owned source data, credentials, preferences, or offline-only data. Legacy cache files may remain until the project's normal cache cleanup.

## Validation

- [x] Change limited to the related file
- [x] Manual review required
- [ ] Confirmed by a project maintainer

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving software security analysis.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.

## Repository guidance

This contribution was prepared with reference to:

- `README.md`
---

## Code change preview

<details>
<summary>Original method</summary>

````kotlin
    private fun scrub(line: String?): String? {
        var newLine = line ?: return null
        scrubTerms.forEach { (scrubTerm, replaceTerm) ->
            newLine = newLine.replace(scrubTerm, replaceTerm.replaceTerm)
        }
        return newLine
    }
````

</details>

### Corrected method

````kotlin
private fun scrub(line: String?): String? {
    var newLine = line ?: return null
    synchronized(scrubTerms) {
        scrubTerms.forEach { (scrubTerm, replaceTerm) ->
            newLine = newLine.replace(scrubTerm, replaceTerm.replaceTerm)
        }
    }
    return newLine
}
````

### Unified diff

````diff
diff --git a/app/src/main/java/io/heckel/ntfy/util/Log.kt b/app/src/main/java/io/heckel/ntfy/util/Log.kt
index 7794a1d..55a1363 100644
--- a/app/src/main/java/io/heckel/ntfy/util/Log.kt
+++ b/app/src/main/java/io/heckel/ntfy/util/Log.kt
@@ -93,8 +93,10 @@ class Log(private val logsDao: LogDao) {
 
     private fun scrub(line: String?): String? {
         var newLine = line ?: return null
-        scrubTerms.forEach { (scrubTerm, replaceTerm) ->
-            newLine = newLine.replace(scrubTerm, replaceTerm.replaceTerm)
+        synchronized(scrubTerms) {
+            scrubTerms.forEach { (scrubTerm, replaceTerm) ->
+                newLine = newLine.replace(scrubTerm, replaceTerm.replaceTerm)
+            }
         }
         return newLine
     }
````
