<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use versioned SHA-256 checksums for file records

**Repository:** `javalc6/rssreader`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `e6413a8ebbe9` |
| Solution revision | `b34f1dee49` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `e2bcaf6745d1127d5ee330187fa15b594feaf650` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding e6413a8ebbe9
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `FileManager.writeFile` in `app/src/main/java/tools/FileManager.java`.

I found that `FileManager` writes and verifies file checksums with MD5. The update and digest calls are ordered correctly, but requesting MD5 is not an allowed digest choice.

I changed checksum records to use a `SHA-256-v1:` marker and Base64-encoded SHA-256 digest. Reads now require that marker, decode the stored digest, and verify it before decoding content; unversioned checksum records are rejected. This removes MD5 digest acquisition while leaving the separate old-format fallback unchanged.

`MessageDigestSpec` is the name of the specific usage rule that was checked.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on static analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/tools/FileManager.java` — `FileManager.readFile and FileManager.writeFile`

````java
    private static final String CHECKSUM_FORMAT_PREFIX = "SHA-256-v1:";
    private static final int CHECKSUM_BASE64_FLAGS = Base64.NO_WRAP | Base64.NO_PADDING;

    private String readFile(InputStream is, boolean onlyNewMode) throws IOException, NoSuchAlgorithmException, JSONException {
        String error;
        BufferedReader br = new BufferedReader(new InputStreamReader(new GZIPInputStream(new BufferedInputStream(is))));
        String restore = br.readLine();
        if (debug)
            Log.d(tag, "readFile:"+restore);
        if (fileHandler.getMimeType().equals(restore)) {
            String checksum = br.readLine();
            restore = br.readLine();
            br.close();

            if (checksum == null || !checksum.startsWith(CHECKSUM_FORMAT_PREFIX)) {
                error = "unsupported checksum format";
            } else if (restore == null) {
                error = "invalid checksum";
            } else {
                try {
                    byte[] expectedDigest = Base64.decode(
                            checksum.substring(CHECKSUM_FORMAT_PREFIX.length()), CHECKSUM_BASE64_FLAGS);
                    MessageDigest digester = MessageDigest.getInstance("SHA-256");
                    digester.update(restore.getBytes(StandardCharsets.UTF_8));

                    if (MessageDigest.isEqual(expectedDigest, digester.digest())) {
                        if (fileHandler.decodeFile(restore)) {//twin
                            Toast.makeText(mActivity, mActivity.getString(backupMode ? R.string.msg_restore_ok : R.string.msg_import_ok), Toast.LENGTH_SHORT).show();
                            return null;
                        } else error = "invalid mimetype";
                    } else {
                        error = "invalid checksum";
                    }
                } catch (IllegalArgumentException e) {
                    error = "invalid checksum";
                }
            }
        } else if (!onlyNewMode) {//in case of backup, use old mode as fallback
            br.close();
            if (fileHandler.decodeFile(restore)) {//twin
                Toast.makeText(mActivity, mActivity.getString(backupMode ? R.string.msg_restore_ok : R.string.msg_import_ok), Toast.LENGTH_SHORT).show();
                return null;
            } else error = "invalid mimetype";
        } else {
            br.close();
            error = "invalid mimetype";
        }
        return error;
    }

    private static void writeFile(GZIPOutputStream ostream, String content, String mimetype) throws NoSuchAlgorithmException, IOException {
        MessageDigest digester = MessageDigest.getInstance("SHA-256");
        digester.update(content.getBytes(StandardCharsets.UTF_8));
        String digest = Base64.encodeToString(digester.digest(), CHECKSUM_BASE64_FLAGS);

        ostream.write(mimetype.getBytes(StandardCharsets.UTF_8));
        ostream.write(EOL.getBytes(StandardCharsets.UTF_8));
        ostream.write((CHECKSUM_FORMAT_PREFIX + digest).getBytes(StandardCharsets.UTF_8));
        ostream.write(EOL.getBytes(StandardCharsets.UTF_8));
        ostream.write(content.getBytes(StandardCharsets.UTF_8));
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/tools/FileManager.java b/app/src/main/java/tools/FileManager.java
index ca1659e..5e3d020 100644
--- a/app/src/main/java/tools/FileManager.java
+++ b/app/src/main/java/tools/FileManager.java
@@ -539,6 +539,9 @@ public final class FileManager {
         }
     }
 
+    private static final String CHECKSUM_FORMAT_PREFIX = "SHA-256-v1:";
+    private static final int CHECKSUM_BASE64_FLAGS = Base64.NO_WRAP | Base64.NO_PADDING;
+
     private String readFile(InputStream is, boolean onlyNewMode) throws IOException, NoSuchAlgorithmException, JSONException {
         String error;
         BufferedReader br = new BufferedReader(new InputStreamReader(new GZIPInputStream(new BufferedInputStream(is))));
@@ -550,17 +553,28 @@ public final class FileManager {
             restore = br.readLine();
             br.close();
 
-            MessageDigest digester = MessageDigest.getInstance("MD5");
-            digester.update(restore.getBytes(StandardCharsets.UTF_8));
-            String digest = Base64.encodeToString(digester.digest(), Base64.NO_WRAP + Base64.NO_PADDING);
-
-            if (checksum.equals(digest)) {
-                if (fileHandler.decodeFile(restore)) {//twin
-                    Toast.makeText(mActivity, mActivity.getString(backupMode ? R.string.msg_restore_ok : R.string.msg_import_ok), Toast.LENGTH_SHORT).show();
-                    return null;
-                } else error = "invalid mimetype";
-            } else {
+            if (checksum == null || !checksum.startsWith(CHECKSUM_FORMAT_PREFIX)) {
+                error = "unsupported checksum format";
+            } else if (restore == null) {
                 error = "invalid checksum";
+            } else {
+                try {
+                    byte[] expectedDigest = Base64.decode(
+                            checksum.substring(CHECKSUM_FORMAT_PREFIX.length()), CHECKSUM_BASE64_FLAGS);
+                    MessageDigest digester = MessageDigest.getInstance("SHA-256");
+                    digester.update(restore.getBytes(StandardCharsets.UTF_8));
+
+                    if (MessageDigest.isEqual(expectedDigest, digester.digest())) {
+                        if (fileHandler.decodeFile(restore)) {//twin
+                            Toast.makeText(mActivity, mActivity.getString(backupMode ? R.string.msg_restore_ok : R.string.msg_import_ok), Toast.LENGTH_SHORT).show();
+                            return null;
+                        } else error = "invalid mimetype";
+                    } else {
+                        error = "invalid checksum";
+                    }
+                } catch (IllegalArgumentException e) {
+                    error = "invalid checksum";
+                }
             }
         } else if (!onlyNewMode) {//in case of backup, use old mode as fallback
             br.close();
@@ -576,13 +590,13 @@ public final class FileManager {
     }
 
     private static void writeFile(GZIPOutputStream ostream, String content, String mimetype) throws NoSuchAlgorithmException, IOException {
-        MessageDigest digester = MessageDigest.getInstance("MD5");
+        MessageDigest digester = MessageDigest.getInstance("SHA-256");
         digester.update(content.getBytes(StandardCharsets.UTF_8));
-        String digest = Base64.encodeToString(digester.digest(), Base64.NO_WRAP + Base64.NO_PADDING);
+        String digest = Base64.encodeToString(digester.digest(), CHECKSUM_BASE64_FLAGS);
 
         ostream.write(mimetype.getBytes(StandardCharsets.UTF_8));
         ostream.write(EOL.getBytes(StandardCharsets.UTF_8));
-        ostream.write(digest.getBytes(StandardCharsets.UTF_8));
+        ostream.write((CHECKSUM_FORMAT_PREFIX + digest).getBytes(StandardCharsets.UTF_8));
         ostream.write(EOL.getBytes(StandardCharsets.UTF_8));
         ostream.write(content.getBytes(StandardCharsets.UTF_8));
     }
````
