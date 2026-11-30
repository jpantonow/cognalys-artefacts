<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 for the runtime discriminator

**Repository:** `orgzly-revived/orgzly-android-revived`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `83f22cfa5b18` |
| Solution revision | `442b4e7bab` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `362d522dfb78cd0fcc49002cbc2d1b0ef59e7670` |

**An earlier run already published a pull request for this finding: https://github.com/orgzly-revived/orgzly-android-revived/pull/1121.** Publishing this revision would open a second one, so it is refused unless `--allow-duplicate-pr` is passed. Update the existing pull request instead.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 83f22cfa5b18
```

---

I found that `MiscUtils.sha1` creates a SHA-1 digest, and `NoteViewModel` uses it for the internal runtime discriminator. SHA-1 is not accepted by the analysis tool's `MessageDigestSpec` rule.

I renamed the helper to `sha256`, switched it to SHA-256, and updated its caller. This preserves the long return shape, exception fallback, and first-eight-byte folding behavior.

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

#### `app/src/main/java/com/orgzly/android/ui/note/NoteViewModel.kt` — `MiscUtils.sha1 call at the note-modification discriminator`

````kotlin
        return MiscUtils.sha256(str)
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
