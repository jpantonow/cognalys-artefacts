<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Replace SHA-1 note hashes with SHA-256

**Repository:** `orgzly-revived/orgzly-android-revived`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `83f22cfa5b18` |
| Solution revision | `d51f03ea8a` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `b9ea1b516bb3474f69bdaae196b7e9853953e1a9` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: Authorize the removal/rename of MiscUtils.sha1 to MiscUtils.sha256 and the corresponding caller migration. The supplied evidence establishes the in-process comparison behavior, but the stated policy requires reviewer authorization for this API transition.
- maintainer_decision: A reviewer must approve removal or rename of the weak-named helper and migration of its resolved callers to the correctly named SHA-256 helper. Gradle build/test/source recheck cannot establish this policy authorization.
- maintainer_decision: The policy conditions support an internal SHA-256 migration, but its forbidden changes require separate rename-safety authorization before the sha1-named helper may be removed or renamed. A reviewer must authorize that transition; leaving the SHA-1 helper in the target file would not remove the reported predicate.
- Obtain maintainer rename-safety authorization to remove the weak-named `sha1` helper and migrate its resolved internal caller to a correctly named `sha256` helper. The supplied policy prohibits this rename/removal without that approval. [MD-CLAIM-004, MD-CLAIM-005]
- Before publication, run the patched module build and available test tasks, compile androidTest sources, and recheck the patched production files to confirm that no `MessageDigest.getInstance("SHA-1")` predicate remains. [MD-CLAIM-001, MD-CLAIM-003]

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 83f22cfa5b18
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that `MiscUtils.sha1` computes the note-modification hash with `SHA-1`, and `NoteViewModel` uses it for both the original hash and later comparison. That violates the `MessageDigestSpec` usage rule: it accepts `SHA-256`, `SHA-384`, `SHA-512`, `SHA256`, `SHA384`, and `SHA512`, not `SHA-1`.

I renamed the helper to `sha256` and updated the note hash caller to use `SHA-256`. The change preserves the existing first-64-bit derivation and exception fallback while keeping the comparison in process. This change removes and renames `MiscUtils.sha1` to `MiscUtils.sha256` and migrates its caller instead of retaining the SHA-1 helper.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:app:assembleFdroidDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/orgzly/android/util/MiscUtils.java` — `MiscUtils.sha1`

````java
    public static long sha256(String s) {
        long l = 0L;

        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            md.update(s.getBytes("UTF-8"));
            byte[] digest = md.digest();

            /* First 64 bits only */
            for (int i = 0; i < 8; ++i) {
                l <<= 8;
                l |= (0xff & digest[i]);
            }

        } catch (Exception e) {
            e.printStackTrace();
        }

        return l;
    }
````

#### `app/src/main/java/com/orgzly/android/ui/note/NoteViewModel.kt` — `NoteViewModel.notePayloadHash`

````kotlin
    /**
     * Hash used to detect note modifications.
     * TODO: Avoid generating org
     */
    private fun notePayloadHash(payload: NotePayload): Long {
        val head = OrgMapper.toOrgHead(payload)

        val parserWriter = OrgParserWriter()
        val str = parserWriter.whiteSpacedHead(head, 1, false)

        return MiscUtils.sha256(str)
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/orgzly/android/ui/note/NoteViewModel.kt b/app/src/main/java/com/orgzly/android/ui/note/NoteViewModel.kt
index 5065f12..6ed3644 100644
--- a/app/src/main/java/com/orgzly/android/ui/note/NoteViewModel.kt
+++ b/app/src/main/java/com/orgzly/android/ui/note/NoteViewModel.kt
@@ -277,7 +277,7 @@ class NoteViewModel(
         val parserWriter = OrgParserWriter()
         val str = parserWriter.whiteSpacedHead(head, 1, false)
 
-        return MiscUtils.sha1(str)
+        return MiscUtils.sha256(str)
     }
 
     fun isNoteModified(): Boolean {
diff --git a/app/src/main/java/com/orgzly/android/util/MiscUtils.java b/app/src/main/java/com/orgzly/android/util/MiscUtils.java
index 0c5f5c5..8d2cf5f 100644
--- a/app/src/main/java/com/orgzly/android/util/MiscUtils.java
+++ b/app/src/main/java/com/orgzly/android/util/MiscUtils.java
@@ -186,11 +186,11 @@ public class MiscUtils {
         return "“" + str + "”";
     }
 
-    public static long sha1(String s) {
+    public static long sha256(String s) {
         long l = 0L;
 
         try {
-            MessageDigest md = MessageDigest.getInstance("SHA-1");
+            MessageDigest md = MessageDigest.getInstance("SHA-256");
             md.update(s.getBytes("UTF-8"));
             byte[] digest = md.digest();
 
````
