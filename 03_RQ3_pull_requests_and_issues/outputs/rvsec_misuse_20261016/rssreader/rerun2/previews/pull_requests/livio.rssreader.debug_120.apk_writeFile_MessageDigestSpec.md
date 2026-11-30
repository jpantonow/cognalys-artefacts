<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Write file checksums with SHA-256

**Repository:** `javalc6/rssreader`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `e6413a8ebbe9` |
| Solution revision | `1d5680e100` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `aa790a6458e188576ce36729eb850e0617691d32` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding e6413a8ebbe9
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `FileManager.writeFile` in `app/src/main/java/tools/FileManager.java`.

I found that `FileManager` currently writes MD5 checksums and verifies every saved record with MD5. The digest API accepts SHA-256, SHA-384, or SHA-512 for this sequence, so the MD5 request is rejected and does not meet the accepted digest flow.

I changed new file writes to use SHA-256 while retaining UTF-8 content and the existing unwrapped, unpadded Base64 representation. Reads now select SHA-256 for 43-character checksums and retain MD5 verification for 22-character legacy checksums; missing or unrecognized checksums are rejected before decoding. This keeps existing MD5/Base64 records readable while validating newly written SHA-256 records.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `MessageDigestSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/tools/FileManager.java` — `FileManager.readFile`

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

            if (checksum == null || restore == null)
                return "invalid checksum";

            MessageDigest digester;
            if (checksum.length() == 43) {
                digester = MessageDigest.getInstance("SHA-256");
            } else if (checksum.length() == 22) {
                digester = MessageDigest.getInstance("MD5");
            } else {
                return "invalid checksum";
            }
            digester.update(restore.getBytes(StandardCharsets.UTF_8));
            String digest = Base64.encodeToString(digester.digest(), Base64.NO_WRAP + Base64.NO_PADDING);

            if (digest.equals(checksum)) {
                if (fileHandler.decodeFile(restore)) {//twin
                    Toast.makeText(mActivity, mActivity.getString(backupMode ? R.string.msg_restore_ok : R.string.msg_import_ok), Toast.LENGTH_SHORT).show();
                    return null;
                } else error = "invalid mimetype";
            } else {
                error = "invalid checksum";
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
````

#### `app/src/main/java/tools/FileManager.java` — `FileManager.writeFile`

````java
    private static void writeFile(GZIPOutputStream ostream, String content, String mimetype) throws NoSuchAlgorithmException, IOException {
        MessageDigest digester = MessageDigest.getInstance("SHA-256");
        digester.update(content.getBytes(StandardCharsets.UTF_8));
        String digest = Base64.encodeToString(digester.digest(), Base64.NO_WRAP + Base64.NO_PADDING);

        ostream.write(mimetype.getBytes(StandardCharsets.UTF_8));
        ostream.write(EOL.getBytes(StandardCharsets.UTF_8));
        ostream.write(digest.getBytes(StandardCharsets.UTF_8));
        ostream.write(EOL.getBytes(StandardCharsets.UTF_8));
        ostream.write(content.getBytes(StandardCharsets.UTF_8));
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/tools/FileManager.java b/app/src/main/java/tools/FileManager.java
index ca1659e..8d73adb 100644
--- a/app/src/main/java/tools/FileManager.java
+++ b/app/src/main/java/tools/FileManager.java
@@ -550,11 +550,21 @@ public final class FileManager {
             restore = br.readLine();
             br.close();
 
-            MessageDigest digester = MessageDigest.getInstance("MD5");
+            if (checksum == null || restore == null)
+                return "invalid checksum";
+
+            MessageDigest digester;
+            if (checksum.length() == 43) {
+                digester = MessageDigest.getInstance("SHA-256");
+            } else if (checksum.length() == 22) {
+                digester = MessageDigest.getInstance("MD5");
+            } else {
+                return "invalid checksum";
+            }
             digester.update(restore.getBytes(StandardCharsets.UTF_8));
             String digest = Base64.encodeToString(digester.digest(), Base64.NO_WRAP + Base64.NO_PADDING);
 
-            if (checksum.equals(digest)) {
+            if (digest.equals(checksum)) {
                 if (fileHandler.decodeFile(restore)) {//twin
                     Toast.makeText(mActivity, mActivity.getString(backupMode ? R.string.msg_restore_ok : R.string.msg_import_ok), Toast.LENGTH_SHORT).show();
                     return null;
@@ -576,7 +586,7 @@ public final class FileManager {
     }
 
     private static void writeFile(GZIPOutputStream ostream, String content, String mimetype) throws NoSuchAlgorithmException, IOException {
-        MessageDigest digester = MessageDigest.getInstance("MD5");
+        MessageDigest digester = MessageDigest.getInstance("SHA-256");
         digester.update(content.getBytes(StandardCharsets.UTF_8));
         String digest = Base64.encodeToString(digester.digest(), Base64.NO_WRAP + Base64.NO_PADDING);
 
````
