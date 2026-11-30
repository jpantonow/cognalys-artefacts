<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Fix <init>

**Repository:** `nelenkov/wwwjdic`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `4e3c203d8253` |
| Solution revision | `60ef7c8d5c` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success_app_module_only` |
| Commit | `ded0ab4e1c4e8ba80bb80a7459c03468093882c5` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 4e3c203d8253
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## What does this implement/fix?

| Property | Value |
|---|---|
| Method | `<init>` |
| Class | `org.nick.wwwjdic.ocr.OcrFormEntity` |
| File | `wwwjdic/src/org/nick/wwwjdic/ocr/OcrFormEntity.java` |
| Specification | `Closeable_MeaninglessClose` |
| Analysis tool | `humanoid` |

## Summary

### Observed dynamic-analysis failure

The dynamic-analysis run by `humanoid` reported (`Closeable_MeaninglessClose`) while exercising `org.nick.wwwjdic.ocr.OcrFormEntity.<init>`:

> Closeable_MeaninglessClose close() has no effect.

### Root cause

The reviewed constructor explicitly invokes `baos.close()` on a locally allocated `java.io.ByteArrayOutputStream`, a governed receiver for the reported Closeable_MeaninglessClose close event. The stream is subsequently retained in `buff` for later output (CLM-001, CLM-002, CLM-003, CLM-004).

### Correction strategy

Apply the localized source-level conformance repair while leaving buffer construction, compression, retention, and entity serialization unchanged. Hold publication for review of deployed-platform behavior and any external lifecycle contract that pipeline validation cannot establish.

### Coordinated changes

- `wwwjdic/src/org/nick/wwwjdic/ocr/OcrFormEntity.java`: ByteArrayOutputStream.close() has no effect here and is removed without changing allocation, compression, stream ownership, serialized multipart content, or the existing constructor API.
- `wwwjdic-android/src/test/java/org/nick/wwwjdic/ocr/OcrFormEntityClosePredicateTest.java`: Creates the requested deterministic source-level regression test. It verifies ByteArrayOutputStream allocation, bitmap compression into that stream, retention in buff, the buff.writeTo(os) serialization path, and absence of a close() invocation on the allocated stream.

### Verification included

- Run the patched module's Gradle build and compare any production failure with the previously documented failure reproduced on the unmodified base commit.
- Run the patched module's unit-test task, including OcrFormEntityClosePredicateTest.
- Compile the patched module's androidTest sources.
- Execute OcrFormEntityClosePredicateTest to confirm the close predicate is absent and the compression and serialization path remains present.
- Execute OcrFormEntityClosePredicateTest to confirm the ByteArrayOutputStream close predicate is absent and the allocation, compression, buff assignment, and buff.writeTo(os) predicates remain present.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] The patched module compiles successfully (`:wwwjdic:compileDebugSources`); the full multi-module build was not completed in this environment
- [ ] Confirmed by a project maintainer

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving static analysis of Android apps.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `wwwjdic/src/org/nick/wwwjdic/ocr/OcrFormEntity.java` — `OcrFormEntity constructor`

````java
    public OcrFormEntity(Bitmap bitmap, int quality, String eclass,
            Integer numberOfTopCandidates) throws IOException {
        ByteArrayOutputStream baos = new ByteArrayOutputStream(BUFF_SIZE);
        bitmap.compress(CompressFormat.JPEG, quality, baos);

        buff = baos;
        int ntop = 1;
        if (numberOfTopCandidates != null) {
            ntop = numberOfTopCandidates;
        }
        trailer = String.format(Locale.US, TRAILER, eclass, ntop);
        setContentType(CONTENT_TYPE);
        setChunked(false);
    }
````

#### `wwwjdic-android/src/test/java/org/nick/wwwjdic/ocr/OcrFormEntityClosePredicateTest.java` — `OcrFormEntityClosePredicateTest regression test`

````java
package org.nick.wwwjdic.ocr;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import junit.framework.TestCase;

public class OcrFormEntityClosePredicateTest extends TestCase {

    private static final String OCR_FORM_ENTITY_PATH =
            "wwwjdic/src/org/nick/wwwjdic/ocr/OcrFormEntity.java";

    public void testConstructorRetainsStreamWithoutClosingIt() throws Exception {
        String source = readSource(findOcrFormEntitySource());

        Matcher allocation = Pattern.compile(
                "ByteArrayOutputStream\\s+([A-Za-z_$][A-Za-z0-9_$]*)\\s*="
                        + "\\s*new\\s+ByteArrayOutputStream\\s*\\(")
                .matcher(source);
        assertTrue("OcrFormEntity must allocate a ByteArrayOutputStream", allocation.find());

        String streamVariable = allocation.group(1);
        assertTrue("OcrFormEntity must compress the bitmap into the allocated stream",
                Pattern.compile("\\.compress\\s*\\([^;]*\\b"
                        + Pattern.quote(streamVariable) + "\\b[^;]*\\)")
                        .matcher(source).find());
        assertTrue("OcrFormEntity must retain the populated stream in buff",
                Pattern.compile("(?:this\\s*\\.\\s*)?buff\\s*=\\s*"
                        + Pattern.quote(streamVariable) + "\\s*;")
                        .matcher(source).find());
        assertTrue("OcrFormEntity must serialize buff through writeTo(OutputStream)",
                Pattern.compile("(?:this\\s*\\.\\s*)?buff\\s*\\.\\s*writeTo"
                        + "\\s*\\(\\s*os\\s*\\)")
                        .matcher(source).find());
        assertFalse("The locally allocated ByteArrayOutputStream must not be closed",
                Pattern.compile("\\b" + Pattern.quote(streamVariable)
                        + "\\s*\\.\\s*close\\s*\\(\\s*\\)")
                        .matcher(source).find());
    }

    private File findOcrFormEntitySource() throws IOException {
        File directory = new File(System.getProperty("user.dir")).getCanonicalFile();
        while (directory != null) {
            File source = new File(directory, OCR_FORM_ENTITY_PATH);
            if (source.isFile()) {
                return source;
            }
            directory = directory.getParentFile();
        }
        fail("Unable to locate " + OCR_FORM_ENTITY_PATH + " from the test working directory");
        return null;
    }

    private String readSource(File source) throws IOException {
        FileInputStream input = new FileInputStream(source);
        ByteArrayOutputStream output = new ByteArrayOutputStream();
        try {
            byte[] buffer = new byte[4096];
            int count;
            while ((count = input.read(buffer)) != -1) {
                output.write(buffer, 0, count);
            }
            return new String(output.toByteArray(), "UTF-8");
        } finally {
            input.close();
            output.close();
        }
    }
}
````

### Unified diff

````diff
diff --git a/wwwjdic-android/src/test/java/org/nick/wwwjdic/ocr/OcrFormEntityClosePredicateTest.java b/wwwjdic-android/src/test/java/org/nick/wwwjdic/ocr/OcrFormEntityClosePredicateTest.java
new file mode 100644
index 0000000..e8508d4
--- /dev/null
+++ b/wwwjdic-android/src/test/java/org/nick/wwwjdic/ocr/OcrFormEntityClosePredicateTest.java
@@ -0,0 +1,73 @@
+package org.nick.wwwjdic.ocr;
+
+import java.io.ByteArrayOutputStream;
+import java.io.File;
+import java.io.FileInputStream;
+import java.io.IOException;
+import java.util.regex.Matcher;
+import java.util.regex.Pattern;
+
+import junit.framework.TestCase;
+
+public class OcrFormEntityClosePredicateTest extends TestCase {
+
+    private static final String OCR_FORM_ENTITY_PATH =
+            "wwwjdic/src/org/nick/wwwjdic/ocr/OcrFormEntity.java";
+
+    public void testConstructorRetainsStreamWithoutClosingIt() throws Exception {
+        String source = readSource(findOcrFormEntitySource());
+
+        Matcher allocation = Pattern.compile(
+                "ByteArrayOutputStream\\s+([A-Za-z_$][A-Za-z0-9_$]*)\\s*="
+                        + "\\s*new\\s+ByteArrayOutputStream\\s*\\(")
+                .matcher(source);
+        assertTrue("OcrFormEntity must allocate a ByteArrayOutputStream", allocation.find());
+
+        String streamVariable = allocation.group(1);
+        assertTrue("OcrFormEntity must compress the bitmap into the allocated stream",
+                Pattern.compile("\\.compress\\s*\\([^;]*\\b"
+                        + Pattern.quote(streamVariable) + "\\b[^;]*\\)")
+                        .matcher(source).find());
+        assertTrue("OcrFormEntity must retain the populated stream in buff",
+                Pattern.compile("(?:this\\s*\\.\\s*)?buff\\s*=\\s*"
+                        + Pattern.quote(streamVariable) + "\\s*;")
+                        .matcher(source).find());
+        assertTrue("OcrFormEntity must serialize buff through writeTo(OutputStream)",
+                Pattern.compile("(?:this\\s*\\.\\s*)?buff\\s*\\.\\s*writeTo"
+                        + "\\s*\\(\\s*os\\s*\\)")
+                        .matcher(source).find());
+        assertFalse("The locally allocated ByteArrayOutputStream must not be closed",
+                Pattern.compile("\\b" + Pattern.quote(streamVariable)
+                        + "\\s*\\.\\s*close\\s*\\(\\s*\\)")
+                        .matcher(source).find());
+    }
+
+    private File findOcrFormEntitySource() throws IOException {
+        File directory = new File(System.getProperty("user.dir")).getCanonicalFile();
+        while (directory != null) {
+            File source = new File(directory, OCR_FORM_ENTITY_PATH);
+            if (source.isFile()) {
+                return source;
+            }
+            directory = directory.getParentFile();
+        }
+        fail("Unable to locate " + OCR_FORM_ENTITY_PATH + " from the test working directory");
+        return null;
+    }
+
+    private String readSource(File source) throws IOException {
+        FileInputStream input = new FileInputStream(source);
+        ByteArrayOutputStream output = new ByteArrayOutputStream();
+        try {
+            byte[] buffer = new byte[4096];
+            int count;
+            while ((count = input.read(buffer)) != -1) {
+                output.write(buffer, 0, count);
+            }
+            return new String(output.toByteArray(), "UTF-8");
+        } finally {
+            input.close();
+            output.close();
+        }
+    }
+}
diff --git a/wwwjdic/src/org/nick/wwwjdic/ocr/OcrFormEntity.java b/wwwjdic/src/org/nick/wwwjdic/ocr/OcrFormEntity.java
index f14dcb5..f1e9e00 100644
--- a/wwwjdic/src/org/nick/wwwjdic/ocr/OcrFormEntity.java
+++ b/wwwjdic/src/org/nick/wwwjdic/ocr/OcrFormEntity.java
@@ -50,7 +50,6 @@ public class OcrFormEntity extends AbstractHttpEntity {
             Integer numberOfTopCandidates) throws IOException {
         ByteArrayOutputStream baos = new ByteArrayOutputStream(BUFF_SIZE);
         bitmap.compress(CompressFormat.JPEG, quality, baos);
-        baos.close();
 
         buff = baos;
         int ntop = 1;
````
