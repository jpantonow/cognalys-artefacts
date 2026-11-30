<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use self-seeded SecureRandom in MainViewModel

**Repository:** `Crazy-Marvin/MetadataRemover`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `40d39da41dec` |
| Solution revision | `be04b4d231` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success_on_analyzed_revision` |
| Commit | `3f41a971c8f302133f2f11288c3f165ed263c89a` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 40d39da41dec
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `MainViewModel.<clinit>` in `app/src/main/java/rocks/poopjournal/metadataremover/viewmodel/MainViewModel.kt`.

I found that the companion-object initializer creates `SecureRandom` with UTF-8 bytes from a hard-coded string, which supplies fixed seed material for filename characters and timestamp offsets. This violates the `SecureRandomSpec` rule because that constructor expects randomized seed input.

I replaced the seeded constructor with `SecureRandom()`, allowing the provider to seed itself. The companion-object random API remains unchanged, and provider-default selection is preserved.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `SecureRandomSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] The change compiles on the analysed revision (`assembleDebug`); the current base branch fails to build in this environment with or without this change

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/rocks/poopjournal/metadataremover/viewmodel/MainViewModel.kt` — `MainViewModel companion-object random initializer`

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
