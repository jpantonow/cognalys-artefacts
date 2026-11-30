<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Remove predictable caller-supplied seed bytes

**Repository:** `Crazy-Marvin/MetadataRemover`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `40d39da41dec` |
| Solution revision | `be04b4d231` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `failed` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is failed; commit hash is missing.

---

## Summary

The dynamic-analysis run by `ape` reported (`SecureRandomSpec`) while exercising `MainViewModel.<clinit>`:

> the constructor expects a byte array observed to come from a randomized source

The static initializer invokes the governed SecureRandom(byte[]) constructor with UTF-8 bytes derived exclusively from the fixed literal "75rgu86gr59ht86". That seed is not randomized or unpredictable, violating c2's required randomized[seed] predicate; the official SecureRandom contract independently requires caller-supplied seed material to be unpredictable.

Replace the explicit literal-derived seed initialization with the rule-supported automatically seeded SecureRandom initialization. This removes the deterministic caller-supplied seed while preserving the existing SecureRandom receiver, filename alphabet, bounded nextInt-based filename generation, and callers of the shared random property.

Changes:

- `app/src/main/java/rocks/poopjournal/metadataremover/viewmodel/MainViewModel.kt`: Removes predictable caller-supplied seed bytes and uses SecureRandom's automatic seeding while preserving the existing shared receiver and its uses.

## How was this tested?

- No automated test was added in this change
- [ ] Build validation has not completed successfully (local preview only)

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving static analysis of Android apps.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/rocks/poopjournal/metadataremover/viewmodel/MainViewModel.kt` — `MainViewModel companion-object random property`

````kotlin
        val random = SecureRandom()
````

### Unified diff

````diff
diff --git a/app/src/main/java/rocks/poopjournal/metadataremover/viewmodel/MainViewModel.kt b/app/src/main/java/rocks/poopjournal/metadataremover/viewmodel/MainViewModel.kt
index 8773368..5f6f5ea 100644
--- a/app/src/main/java/rocks/poopjournal/metadataremover/viewmodel/MainViewModel.kt
+++ b/app/src/main/java/rocks/poopjournal/metadataremover/viewmodel/MainViewModel.kt
@@ -43,7 +43,7 @@ class MainViewModel @Inject constructor(
 ) : ViewModel() {
 
     companion object {
-        val random = SecureRandom("75rgu86gr59ht86".toByteArray(Charsets.UTF_8))
+        val random = SecureRandom()
         const val FILE_NAME_ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
         const val FILE_NAME_LENGTH = 10
     }
````
