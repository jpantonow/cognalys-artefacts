<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 checksums for FileManager records

**Repository:** `javalc6/rssreader`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `e6413a8ebbe9` |
| Solution revision | `55c0864689` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `ef1d8d7cf3970d3464e65286657fea6349c48ef1` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding e6413a8ebbe9
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `FileManager.writeFile` in `app/src/main/java/tools/FileManager.java`.

I found that FileManager’s checksum flow acquired an MD5 `MessageDigest` before updating it and producing a digest. Although the update and digest calls were in the expected order, MD5 is not an accepted algorithm for creating the digest.

I changed FileManager to use SHA-256 and added a `SHA-256:v1:` prefix to newly persisted checksum records. `readFile` now validates the record format and checksum before decoding, and rejects unversioned legacy checksums without acquiring an MD5 digest. This keeps the existing FileManager entry points and digest call order intact while making the stored checksum format explicit.

`MessageDigestSpec` is the name of the specific usage rule that was checked.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on static analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/tools/FileManager.java` — `tools.FileManager checksum record constants`

````java
    private final static String EOL = "\r\n"; //DO NOT CHANGE
    private static final String CHECKSUM_ALGORITHM = "SHA-256";
    private static final String CHECKSUM_RECORD_PREFIX = CHECKSUM_ALGORITHM + ":v1:";
    private static String debug_info = null; // used to show debug info in Credits hidden information
````

#### `app/src/main/java/tools/FileManager.java` — `tools.FileManager.writeFile and tools.FileManager.readFile`

````java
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

            if (checksum == null || restore == null) {
                error = "invalid checksum";
            } else if (!checksum.startsWith(CHECKSUM_RECORD_PREFIX)) {
                error = "unsupported legacy checksum";
            } else if (checksum.length() == CHECKSUM_RECORD_PREFIX.length()) {
                error = "invalid checksum";
            } else {
                MessageDigest digester = MessageDigest.getInstance(CHECKSUM_ALGORITHM);
                digester.update(restore.getBytes(StandardCharsets.UTF_8));
                String digest = Base64.encodeToString(digester.digest(), Base64.NO_WRAP + Base64.NO_PADDING);
                String expectedChecksum = CHECKSUM_RECORD_PREFIX + digest;

                if (MessageDigest.isEqual(checksum.getBytes(StandardCharsets.UTF_8),
                        expectedChecksum.getBytes(StandardCharsets.UTF_8))) {
                    if (fileHandler.decodeFile(restore)) {//twin
                        Toast.makeText(mActivity, mActivity.getString(backupMode ? R.string.msg_restore_ok : R.string.msg_import_ok), Toast.LENGTH_SHORT).show();
                        return null;
                    } else error = "invalid mimetype";
                } else {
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
        MessageDigest digester = MessageDigest.getInstance(CHECKSUM_ALGORITHM);
        digester.update(content.getBytes(StandardCharsets.UTF_8));
        String digest = Base64.encodeToString(digester.digest(), Base64.NO_WRAP + Base64.NO_PADDING);
        String checksum = CHECKSUM_RECORD_PREFIX + digest;

        ostream.write(mimetype.getBytes(StandardCharsets.UTF_8));
        ostream.write(EOL.getBytes(StandardCharsets.UTF_8));
        ostream.write(checksum.getBytes(StandardCharsets.UTF_8));
        ostream.write(EOL.getBytes(StandardCharsets.UTF_8));
        ostream.write(content.getBytes(StandardCharsets.UTF_8));
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/tools/FileManager.java b/app/src/main/java/tools/FileManager.java
index ca1659e..8e67c35 100644
--- a/app/src/main/java/tools/FileManager.java
+++ b/app/src/main/java/tools/FileManager.java
@@ -82,6 +82,8 @@ public final class FileManager {
     private static final String PROVIDER_INTERFACE = "android.content.action.DOCUMENTS_PROVIDER";
 
     private final static String EOL = "\r\n"; //DO NOT CHANGE
+    private static final String CHECKSUM_ALGORITHM = "SHA-256";
+    private static final String CHECKSUM_RECORD_PREFIX = CHECKSUM_ALGORITHM + ":v1:";
     private static String debug_info = null; // used to show debug info in Credits hidden information
 
     private final Activity mActivity;
@@ -550,17 +552,27 @@ public final class FileManager {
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
+            if (checksum == null || restore == null) {
+                error = "invalid checksum";
+            } else if (!checksum.startsWith(CHECKSUM_RECORD_PREFIX)) {
+                error = "unsupported legacy checksum";
+            } else if (checksum.length() == CHECKSUM_RECORD_PREFIX.length()) {
                 error = "invalid checksum";
+            } else {
+                MessageDigest digester = MessageDigest.getInstance(CHECKSUM_ALGORITHM);
+                digester.update(restore.getBytes(StandardCharsets.UTF_8));
+                String digest = Base64.encodeToString(digester.digest(), Base64.NO_WRAP + Base64.NO_PADDING);
+                String expectedChecksum = CHECKSUM_RECORD_PREFIX + digest;
+
+                if (MessageDigest.isEqual(checksum.getBytes(StandardCharsets.UTF_8),
+                        expectedChecksum.getBytes(StandardCharsets.UTF_8))) {
+                    if (fileHandler.decodeFile(restore)) {//twin
+                        Toast.makeText(mActivity, mActivity.getString(backupMode ? R.string.msg_restore_ok : R.string.msg_import_ok), Toast.LENGTH_SHORT).show();
+                        return null;
+                    } else error = "invalid mimetype";
+                } else {
+                    error = "invalid checksum";
+                }
             }
         } else if (!onlyNewMode) {//in case of backup, use old mode as fallback
             br.close();
@@ -576,13 +588,14 @@ public final class FileManager {
     }
 
     private static void writeFile(GZIPOutputStream ostream, String content, String mimetype) throws NoSuchAlgorithmException, IOException {
-        MessageDigest digester = MessageDigest.getInstance("MD5");
+        MessageDigest digester = MessageDigest.getInstance(CHECKSUM_ALGORITHM);
         digester.update(content.getBytes(StandardCharsets.UTF_8));
         String digest = Base64.encodeToString(digester.digest(), Base64.NO_WRAP + Base64.NO_PADDING);
+        String checksum = CHECKSUM_RECORD_PREFIX + digest;
 
         ostream.write(mimetype.getBytes(StandardCharsets.UTF_8));
         ostream.write(EOL.getBytes(StandardCharsets.UTF_8));
-        ostream.write(digest.getBytes(StandardCharsets.UTF_8));
+        ostream.write(checksum.getBytes(StandardCharsets.UTF_8));
         ostream.write(EOL.getBytes(StandardCharsets.UTF_8));
         ostream.write(content.getBytes(StandardCharsets.UTF_8));
     }
````
