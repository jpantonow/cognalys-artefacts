<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Fix loadAppKeyStore

**Repository:** `nextcloud/news-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `3a742828d54a` |
| Solution revision | `b653987a05` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `fdedd67f191543561b0a7be9ffe3318bcf82a1ed` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 3a742828d54a
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## What does this implement/fix?

| Property | Value |
|---|---|
| Method | `loadAppKeyStore` |
| Class | `de.luhmer.owncloudnewsreader.ssl.MemorizingTrustManager` |
| File | `News-Android-App/src/main/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManager.java` |
| Specification | `KeyStoreSpec` |
| Analysis tool | `ape` |

## Summary

### Root cause

On the readable keyStoreFile branch, the same java.security.KeyStore local variable ks is used in the source-level sequence Get, Load, Load. KeyStoreSpec permits Get followed by one Load and then only its modeled read/write repetitions; a second Load is not permitted.

### Correction strategy

Preserve KeyStore.getDefaultType(), the existing persisted-file input, and the existing password values; correct only the lifecycle control flow so future provider/default-type changes do not depend on reloading an already initialized KeyStore instance.

### Coordinated changes

- `News-Android-App/src/main/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManager.java`: Avoids loading an empty store and then loading the persisted file into the same KeyStore receiver. Readable files are loaded directly; absent or unreadable files use the empty initialization path; and persisted-load failures retain caught, non-propagating behavior by returning a newly obtained, initialized empty fallback receiver.
- `News-Android-App/src/androidTest/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManagerTest.java`: Adds isolated instrumentation coverage through the existing construction path and package-private loader/trust-manager seams. A valid default-type keystore persisted with the established MTM password must retain its entry after loading; absent and readable-malformed files must remain non-propagating and return initialized empty stores usable by the application trust-manager path.

### Verification included

- Edit and run News-Android-App/src/androidTest/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManagerTest.java: verify readable persisted-keystore content is available through the constructed loader/trust-manager path.
- Edit and run News-Android-App/src/androidTest/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManagerTest.java: verify absent or unreadable persisted storage yields a usable initialized empty KeyStore.
- Edit and run News-Android-App/src/androidTest/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManagerTest.java: verify readable malformed persisted storage does not propagate the load failure and yields an initialized empty fallback KeyStore.
- Perform a deterministic source-level check that each KeyStore receiver in loadAppKeyStore has exactly one load invocation.
- Run the patched module build, unit tests, androidTest compilation, and the instrumentation regression test class.
- Compile and execute MemorizingTrustManagerTest as an Android instrumentation test.
- Run the patched module Gradle build and unit-test task and compile androidTest sources.
- Perform the required deterministic source-level protocol recheck that each KeyStore receiver in loadAppKeyStore is loaded at most once.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] Project compiles successfully (`:news-android-app:assembleDevDebugAndroidTest`)
- [ ] Confirmed by a project maintainer

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving software security analysis.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `News-Android-App/src/main/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManager.java` — `MemorizingTrustManager.loadAppKeyStore`

````java
	KeyStore loadAppKeyStore() {
		KeyStore ks;
		try {
			ks = KeyStore.getInstance(KeyStore.getDefaultType());
		} catch (KeyStoreException e) {
			Log.e(TAG, "getAppKeyStore()", e);
			return null;
		}
		try {
			if(keyStoreFile.canRead()) {
				ks.load(new java.io.FileInputStream(keyStoreFile), "MTM".toCharArray());
			} else {
				ks.load(null, null);
			}
		} catch (Exception e) {
			Log.e(TAG, "getAppKeyStore(" + keyStoreFile + ")", e);
			try {
				ks = KeyStore.getInstance(KeyStore.getDefaultType());
				ks.load(null, null);
			} catch (Exception fallbackException) {
				Log.e(TAG, "getAppKeyStore()", fallbackException);
			}
		}
		return ks;
	}
````

#### `News-Android-App/src/androidTest/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManagerTest.java` — `MemorizingTrustManagerTest`

````java
package de.luhmer.owncloudnewsreader.ssl;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNotNull;
import static org.junit.Assert.assertTrue;

import android.content.Context;

import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.platform.app.InstrumentationRegistry;

import org.junit.After;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.security.KeyStore;
import java.security.KeyStore.PasswordProtection;
import java.security.KeyStore.SecretKeyEntry;

import javax.crypto.spec.SecretKeySpec;

@RunWith(AndroidJUnit4.class)
public class MemorizingTrustManagerTest {
    private static final String PERSISTED_ALIAS = "persisted-secret";
    private static final char[] KEY_STORE_PASSWORD = "MTM".toCharArray();

    private Context context;
    private File testDirectory;

    @Before
    public void setUp() {
        context = InstrumentationRegistry.getInstrumentation().getTargetContext();
        testDirectory = new File(
                context.getCacheDir(),
                "memorizing-trust-manager-" + System.nanoTime());
        assertTrue(testDirectory.mkdirs());
    }

    @After
    public void tearDown() {
        MemorizingTrustManager.setKeyStoreFile(
                context.getCacheDir().getAbsolutePath(),
                "memorizing-trust-manager-reset-" + System.nanoTime());
        deleteRecursively(testDirectory);
    }

    @Test
    public void readablePersistedKeyStoreIsLoadedWithItsPersistedContent() throws Exception {
        File persistedFile = new File(testDirectory, "valid-keystore");
        KeyStore persisted = KeyStore.getInstance(KeyStore.getDefaultType());
        persisted.load(null, KEY_STORE_PASSWORD);
        persisted.setEntry(
                PERSISTED_ALIAS,
                new SecretKeyEntry(new SecretKeySpec(new byte[] {
                        1, 2, 3, 4, 5, 6, 7, 8,
                        9, 10, 11, 12, 13, 14, 15, 16
                }, "AES")),
                new PasswordProtection(KEY_STORE_PASSWORD));
        try (FileOutputStream output = new FileOutputStream(persistedFile)) {
            persisted.store(output, KEY_STORE_PASSWORD);
        }
        assertTrue(persistedFile.isFile());
        assertTrue(persistedFile.canRead());

        MemorizingTrustManager.setKeyStoreFile(
                testDirectory.getAbsolutePath(), persistedFile.getName());
        MemorizingTrustManager trustManager = new MemorizingTrustManager(context);

        KeyStore loaded = trustManager.loadAppKeyStore();

        assertTrue(loaded.containsAlias(PERSISTED_ALIAS));
        assertTrue(loaded.isKeyEntry(PERSISTED_ALIAS));
        assertNotNull(trustManager.getTrustManager(loaded));
    }

    @Test
    public void absentPersistedKeyStoreReturnsInitializedEmptyFallback() throws Exception {
        File missingFile = new File(testDirectory, "missing-keystore");
        assertFalse(missingFile.exists());
        MemorizingTrustManager.setKeyStoreFile(
                testDirectory.getAbsolutePath(), missingFile.getName());

        MemorizingTrustManager trustManager = new MemorizingTrustManager(context);
        KeyStore loaded = trustManager.loadAppKeyStore();

        assertNotNull(loaded);
        assertEquals(0, loaded.size());
        assertFalse(loaded.aliases().hasMoreElements());
        assertNotNull(trustManager.getTrustManager(loaded));
    }

    @Test
    public void readableMalformedPersistedKeyStoreReturnsInitializedEmptyFallback() throws Exception {
        File malformedFile = new File(testDirectory, "malformed-keystore");
        try (FileOutputStream output = new FileOutputStream(malformedFile)) {
            output.write(new byte[] { 0x01, 0x23, 0x45, 0x67 });
        }
        assertTrue(malformedFile.isFile());
        assertTrue(malformedFile.canRead());
        MemorizingTrustManager.setKeyStoreFile(
                testDirectory.getAbsolutePath(), malformedFile.getName());

        MemorizingTrustManager trustManager = new MemorizingTrustManager(context);
        KeyStore loaded = trustManager.loadAppKeyStore();

        assertNotNull(loaded);
        assertEquals(0, loaded.size());
        assertFalse(loaded.aliases().hasMoreElements());
        assertNotNull(trustManager.getTrustManager(loaded));
    }

    private static void deleteRecursively(File file) {
        if (file == null || !file.exists()) {
            return;
        }
        if (file.isDirectory()) {
            File[] children = file.listFiles();
            if (children != null) {
                for (File child : children) {
                    deleteRecursively(child);
                }
            }
        }
        file.delete();
    }
}
````

### Unified diff

````diff
diff --git a/News-Android-App/src/androidTest/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManagerTest.java b/News-Android-App/src/androidTest/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManagerTest.java
new file mode 100644
index 0000000..d1484c1
--- /dev/null
+++ b/News-Android-App/src/androidTest/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManagerTest.java
@@ -0,0 +1,131 @@
+package de.luhmer.owncloudnewsreader.ssl;
+
+import static org.junit.Assert.assertEquals;
+import static org.junit.Assert.assertFalse;
+import static org.junit.Assert.assertNotNull;
+import static org.junit.Assert.assertTrue;
+
+import android.content.Context;
+
+import androidx.test.ext.junit.runners.AndroidJUnit4;
+import androidx.test.platform.app.InstrumentationRegistry;
+
+import org.junit.After;
+import org.junit.Before;
+import org.junit.Test;
+import org.junit.runner.RunWith;
+
+import java.io.File;
+import java.io.FileOutputStream;
+import java.io.IOException;
+import java.security.KeyStore;
+import java.security.KeyStore.PasswordProtection;
+import java.security.KeyStore.SecretKeyEntry;
+
+import javax.crypto.spec.SecretKeySpec;
+
+@RunWith(AndroidJUnit4.class)
+public class MemorizingTrustManagerTest {
+    private static final String PERSISTED_ALIAS = "persisted-secret";
+    private static final char[] KEY_STORE_PASSWORD = "MTM".toCharArray();
+
+    private Context context;
+    private File testDirectory;
+
+    @Before
+    public void setUp() {
+        context = InstrumentationRegistry.getInstrumentation().getTargetContext();
+        testDirectory = new File(
+                context.getCacheDir(),
+                "memorizing-trust-manager-" + System.nanoTime());
+        assertTrue(testDirectory.mkdirs());
+    }
+
+    @After
+    public void tearDown() {
+        MemorizingTrustManager.setKeyStoreFile(
+                context.getCacheDir().getAbsolutePath(),
+                "memorizing-trust-manager-reset-" + System.nanoTime());
+        deleteRecursively(testDirectory);
+    }
+
+    @Test
+    public void readablePersistedKeyStoreIsLoadedWithItsPersistedContent() throws Exception {
+        File persistedFile = new File(testDirectory, "valid-keystore");
+        KeyStore persisted = KeyStore.getInstance(KeyStore.getDefaultType());
+        persisted.load(null, KEY_STORE_PASSWORD);
+        persisted.setEntry(
+                PERSISTED_ALIAS,
+                new SecretKeyEntry(new SecretKeySpec(new byte[] {
+                        1, 2, 3, 4, 5, 6, 7, 8,
+                        9, 10, 11, 12, 13, 14, 15, 16
+                }, "AES")),
+                new PasswordProtection(KEY_STORE_PASSWORD));
+        try (FileOutputStream output = new FileOutputStream(persistedFile)) {
+            persisted.store(output, KEY_STORE_PASSWORD);
+        }
+        assertTrue(persistedFile.isFile());
+        assertTrue(persistedFile.canRead());
+
+        MemorizingTrustManager.setKeyStoreFile(
+                testDirectory.getAbsolutePath(), persistedFile.getName());
+        MemorizingTrustManager trustManager = new MemorizingTrustManager(context);
+
+        KeyStore loaded = trustManager.loadAppKeyStore();
+
+        assertTrue(loaded.containsAlias(PERSISTED_ALIAS));
+        assertTrue(loaded.isKeyEntry(PERSISTED_ALIAS));
+        assertNotNull(trustManager.getTrustManager(loaded));
+    }
+
+    @Test
+    public void absentPersistedKeyStoreReturnsInitializedEmptyFallback() throws Exception {
+        File missingFile = new File(testDirectory, "missing-keystore");
+        assertFalse(missingFile.exists());
+        MemorizingTrustManager.setKeyStoreFile(
+                testDirectory.getAbsolutePath(), missingFile.getName());
+
+        MemorizingTrustManager trustManager = new MemorizingTrustManager(context);
+        KeyStore loaded = trustManager.loadAppKeyStore();
+
+        assertNotNull(loaded);
+        assertEquals(0, loaded.size());
+        assertFalse(loaded.aliases().hasMoreElements());
+        assertNotNull(trustManager.getTrustManager(loaded));
+    }
+
+    @Test
+    public void readableMalformedPersistedKeyStoreReturnsInitializedEmptyFallback() throws Exception {
+        File malformedFile = new File(testDirectory, "malformed-keystore");
+        try (FileOutputStream output = new FileOutputStream(malformedFile)) {
+            output.write(new byte[] { 0x01, 0x23, 0x45, 0x67 });
+        }
+        assertTrue(malformedFile.isFile());
+        assertTrue(malformedFile.canRead());
+        MemorizingTrustManager.setKeyStoreFile(
+                testDirectory.getAbsolutePath(), malformedFile.getName());
+
+        MemorizingTrustManager trustManager = new MemorizingTrustManager(context);
+        KeyStore loaded = trustManager.loadAppKeyStore();
+
+        assertNotNull(loaded);
+        assertEquals(0, loaded.size());
+        assertFalse(loaded.aliases().hasMoreElements());
+        assertNotNull(trustManager.getTrustManager(loaded));
+    }
+
+    private static void deleteRecursively(File file) {
+        if (file == null || !file.exists()) {
+            return;
+        }
+        if (file.isDirectory()) {
+            File[] children = file.listFiles();
+            if (children != null) {
+                for (File child : children) {
+                    deleteRecursively(child);
+                }
+            }
+        }
+        file.delete();
+    }
+}
diff --git a/News-Android-App/src/main/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManager.java b/News-Android-App/src/main/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManager.java
index ce5d5aa..c28cfd3 100644
--- a/News-Android-App/src/main/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManager.java
+++ b/News-Android-App/src/main/java/de/luhmer/owncloudnewsreader/ssl/MemorizingTrustManager.java
@@ -304,12 +304,19 @@ public class MemorizingTrustManager implements X509TrustManager {
 			return null;
 		}
 		try {
-			ks.load(null, null);
 			if(keyStoreFile.canRead()) {
 				ks.load(new java.io.FileInputStream(keyStoreFile), "MTM".toCharArray());
+			} else {
+				ks.load(null, null);
 			}
 		} catch (Exception e) {
 			Log.e(TAG, "getAppKeyStore(" + keyStoreFile + ")", e);
+			try {
+				ks = KeyStore.getInstance(KeyStore.getDefaultType());
+				ks.load(null, null);
+			} catch (Exception fallbackException) {
+				Log.e(TAG, "getAppKeyStore()", fallbackException);
+			}
 		}
 		return ks;
 	}
````
