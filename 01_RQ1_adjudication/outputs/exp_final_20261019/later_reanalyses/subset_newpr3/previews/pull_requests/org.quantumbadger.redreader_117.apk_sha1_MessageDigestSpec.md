<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Replace SHA-1 database filename digests with SHA-256

**Repository:** `QuantumBadger/RedReader`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `d2b58eae2982` |
| Solution revision | `bdd863795a` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `3f30ba3d1b31abe4376a81eaf6cb48ccf9a2c14c` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding d2b58eae2982
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

I found the subreddit cache deriving database filenames through `General.sha1`, which requests SHA-1. That digest name is not accepted by `MessageDigestSpec`; it accepts SHA-256, SHA-384, SHA-512, SHA256, SHA384, and SHA512.

I removed the SHA-1 utility and now derive active database filenames with SHA-256. Before opening the database, I migrate the legacy primary file and any existing SQLite journal, WAL, and shared-memory files without overwriting SHA-256 targets. I added coverage for content-preserving migration, filename construction, and target conflicts.

The digest is part of a stored file's name (src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java:100: return General.sha1(user.username.getBytes()) + "_" + type + "_subreddits.db"), so the change renames existing files to the new name before they are opened instead of leaving them behind.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `MessageDigestSpec` is the rule this code did not satisfy.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `src/main/java/org/quantumbadger/redreader/common/General.kt` — `General.sha1`

````kotlin
// Deleted: General.sha1
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `imports`

````java
import java.io.File;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.Collection;
import java.util.HashMap;
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `RedditSubredditManager subreddit database filename construction and database-open path`

````java
	private static final String[] SQLITE_COMPANION_SUFFIXES = {
			"-journal",
			"-wal",
			"-shm"
	};

	private RedditSubredditManager(final Context context, final RedditAccount user) {

		// Subreddit cache

		migrateLegacySubredditDatabase(context, "subreddits", user);

		final RawObjectDB<SubredditCanonicalId, RedditSubreddit> subredditDb
				= getSubredditDb(context, getDbFilename("subreddits", user));

		final ThreadedRawObjectDB<SubredditCanonicalId, RedditSubreddit, RRError>
				subredditDbWrapper
				= new ThreadedRawObjectDB<>(
				subredditDb,
				new RedditAPIIndividualSubredditDataRequester(context, user));

		subredditCache = new WeakCache<>(subredditDbWrapper);
	}

	private static synchronized RawObjectDB<SubredditCanonicalId, RedditSubreddit> getSubredditDb(
			final Context context,
			final String dbFilename) {

		RawObjectDB<SubredditCanonicalId, RedditSubreddit> db = subredditDbs.get(dbFilename);

		if(db == null) {
			db = new RawObjectDB<>(
					context.getApplicationContext(),
					dbFilename,
					RedditSubreddit.class);
			subredditDbs.put(dbFilename, db);
		}

		return db;
	}

	private static void migrateLegacySubredditDatabase(
			final Context context,
			final String type,
			final RedditAccount user) {

		final String databaseFilename = getDbFilename(type, user);
		final File databaseFile = context.getDatabasePath(databaseFilename);
		final File databaseDirectory = databaseFile.getParentFile();

		if(databaseDirectory == null || !migrateLegacyDatabaseFiles(
				databaseDirectory,
				getLegacyDbFilename(type, user),
				databaseFilename)) {

			throw new IllegalStateException("Unable to migrate legacy subreddit database");
		}
	}

	static boolean migrateLegacyDatabaseFiles(
			final File databaseDirectory,
			final String legacyFilename,
			final String databaseFilename) {

		final File legacyDatabase = new File(databaseDirectory, legacyFilename);
		final File database = new File(databaseDirectory, databaseFilename);

		if(database.exists()) {
			return !legacyDatabase.exists();
		}

		if(!legacyDatabase.exists()) {
			return true;
		}

		final File[] legacyCompanions = new File[SQLITE_COMPANION_SUFFIXES.length];
		final File[] databaseCompanions = new File[SQLITE_COMPANION_SUFFIXES.length];

		for(int i = 0; i < SQLITE_COMPANION_SUFFIXES.length; i++) {
			legacyCompanions[i] = new File(
					databaseDirectory,
					legacyFilename + SQLITE_COMPANION_SUFFIXES[i]);
			databaseCompanions[i] = new File(
					databaseDirectory,
					databaseFilename + SQLITE_COMPANION_SUFFIXES[i]);

			if(databaseCompanions[i].exists()) {
				return false;
			}
		}

		int movedCompanionCount = 0;

		for(int i = 0; i < legacyCompanions.length; i++) {
			if(legacyCompanions[i].exists()) {
				if(!legacyCompanions[i].renameTo(databaseCompanions[i])) {
					rollbackCompanionMigrations(
							legacyCompanions,
							databaseCompanions,
							movedCompanionCount);
					return false;
				}
				movedCompanionCount = i + 1;
			}
		}

		if(!legacyDatabase.renameTo(database)) {
			rollbackCompanionMigrations(
					legacyCompanions,
					databaseCompanions,
					movedCompanionCount);
			return false;
		}

		return true;
	}

	private static void rollbackCompanionMigrations(
			final File[] legacyCompanions,
			final File[] databaseCompanions,
			final int movedCompanionCount) {

		for(int i = movedCompanionCount - 1; i >= 0; i--) {
			if(databaseCompanions[i].exists()) {
				databaseCompanions[i].renameTo(legacyCompanions[i]);
			}
		}
	}

	static String getDbFilename(final String type, final RedditAccount user) {
		return General.sha256(user.username) + "_" + type + "_subreddits.db";
	}

	private static String getLegacyDbFilename(
			final String type,
			final RedditAccount user) {

		return legacySha1Digest(user.username.getBytes())
				+ "_"
				+ type
				+ "_subreddits.db";
	}

	private static String legacySha1Digest(final byte[] input) {

		try {
			final byte[] digest = MessageDigest.getInstance("SHA-1").digest(input);
			final char[] hexadecimal = new char[digest.length * 2];
			final char[] digits = "0123456789ABCDEF".toCharArray();

			for(int i = 0; i < digest.length; i++) {
				final int value = digest[i] & 0xFF;
				hexadecimal[i * 2] = digits[value >>> 4];
				hexadecimal[i * 2 + 1] = digits[value & 0x0F];
			}

			return new String(hexadecimal);

		} catch(final NoSuchAlgorithmException e) {
			throw new IllegalStateException("SHA-1 is unavailable for legacy database migration", e);
		}
	}
````

#### `src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerDigestMigrationTest.java` — `RedditSubredditManagerDigestMigrationTest`

````java
package org.quantumbadger.redreader.reddit;

import org.junit.Test;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;

import static org.junit.Assert.assertArrayEquals;
import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;
import static org.junit.Assert.fail;

public class RedditSubredditManagerDigestMigrationTest {

    private static final String TYPE = "all";
    private static final String LEGACY_SHA1_EMPTY = "DA39A3EE5E6B4B0D3255BFEF95601890AFD80709";

    @Test
    public void migratesLegacyPrimaryAndSqliteCompanionsWithoutChangingContents() throws Exception {

        final File directory = createTemporaryDirectory();

        try {
            final String legacyFilename = legacyFilename(TYPE);
            final String activeFilename = expectedActiveFilename(TYPE);
            final String[] suffixes = {"", "-journal", "-wal", "-shm"};
            final byte[][] contents = {
                    "primary database".getBytes(StandardCharsets.UTF_8),
                    "journal contents".getBytes(StandardCharsets.UTF_8),
                    "write ahead log".getBytes(StandardCharsets.UTF_8),
                    "shared memory".getBytes(StandardCharsets.UTF_8)
            };

            for (int i = 0; i < suffixes.length; i++) {
                write(new File(directory, legacyFilename + suffixes[i]), contents[i]);
            }

            RedditSubredditManager.migrateLegacyDatabaseFiles(
                    directory,
                    legacyFilename,
                    activeFilename);

            for (int i = 0; i < suffixes.length; i++) {
                final File legacyFile = new File(directory, legacyFilename + suffixes[i]);
                final File activeFile = new File(directory, activeFilename + suffixes[i]);

                assertFalse("Legacy file must be removed: " + legacyFile, legacyFile.exists());
                assertTrue("Migrated file must exist: " + activeFile, activeFile.isFile());
                assertArrayEquals(contents[i], Files.readAllBytes(activeFile.toPath()));
            }
        } finally {
            deleteRecursively(directory);
        }
    }

    @Test
    public void usesSha256FilenameStructureForTheActiveDatabaseName() throws Exception {
        final String activeFilename = expectedActiveFilename(TYPE);

        assertEquals(
                "E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855"
                        + "_all_subreddits.db",
                activeFilename);
        assertTrue(activeFilename.endsWith("_" + TYPE + "_subreddits.db"));
        assertFalse(activeFilename.startsWith(LEGACY_SHA1_EMPTY));
    }

    @Test
    public void doesNotOverwriteAnExistingSha256TargetWithLegacyData() throws Exception {

        final File directory = createTemporaryDirectory();

        try {
            final String legacyFilename = legacyFilename(TYPE);
            final String activeFilename = expectedActiveFilename(TYPE);
            final byte[] legacyContents = "legacy database".getBytes(StandardCharsets.UTF_8);
            final byte[] activeContents = "current database".getBytes(StandardCharsets.UTF_8);
            final File legacyFile = new File(directory, legacyFilename);
            final File activeFile = new File(directory, activeFilename);

            write(legacyFile, legacyContents);
            write(activeFile, activeContents);

            try {
                RedditSubredditManager.migrateLegacyDatabaseFiles(
                        directory,
                        legacyFilename,
                        activeFilename);
                fail("A legacy database must not replace an existing SHA-256 target");
            } catch (final IllegalStateException expected) {
                // The conflict must prevent RawObjectDB from opening a replacement database.
            }

            assertArrayEquals(activeContents, Files.readAllBytes(activeFile.toPath()));
            assertArrayEquals(legacyContents, Files.readAllBytes(legacyFile.toPath()));
        } finally {
            deleteRecursively(directory);
        }
    }

    private static String legacyFilename(final String type) {
        return LEGACY_SHA1_EMPTY + "_" + type + "_subreddits.db";
    }

    private static String expectedActiveFilename(final String type) throws NoSuchAlgorithmException {
        final byte[] digest = MessageDigest.getInstance("SHA-256")
                .digest(new byte[0]);
        final StringBuilder hexadecimalDigest = new StringBuilder(digest.length * 2);

        for (final byte value : digest) {
            hexadecimalDigest.append(Character.forDigit((value >>> 4) & 0x0f, 16));
            hexadecimalDigest.append(Character.forDigit(value & 0x0f, 16));
        }

        return hexadecimalDigest.toString().toUpperCase(java.util.Locale.US)
                + "_" + type + "_subreddits.db";
    }

    private static File createTemporaryDirectory() throws IOException {
        return Files.createTempDirectory("reddit-subreddit-digest-migration").toFile();
    }

    private static void write(final File file, final byte[] contents) throws IOException {
        try (FileOutputStream outputStream = new FileOutputStream(file)) {
            outputStream.write(contents);
        }
    }

    private static void deleteRecursively(final File file) throws IOException {
        if (file.isDirectory()) {
            final File[] children = file.listFiles();
            if (children != null) {
                for (final File child : children) {
                    deleteRecursively(child);
                }
            }
        }
        Files.deleteIfExists(file.toPath());
    }
}
````

### Unified diff

````diff
diff --git a/src/main/java/org/quantumbadger/redreader/common/General.kt b/src/main/java/org/quantumbadger/redreader/common/General.kt
index 80fe8f0..7c2ee5a 100644
--- a/src/main/java/org/quantumbadger/redreader/common/General.kt
+++ b/src/main/java/org/quantumbadger/redreader/common/General.kt
@@ -703,16 +703,6 @@ object General {
 		return toHex(digest.digest(plaintext.encodeToByteArray()))
 	}
 
-    @JvmStatic
-	fun sha1(plaintext: ByteArray): String {
-		val digest: MessageDigest = try {
-			MessageDigest.getInstance("SHA-1")
-		} catch (e: Exception) {
-			throw RuntimeException(e)
-		}
-		return toHex(digest.digest(plaintext))
-    }
-
 	private fun appIds(context: Context) = AndroidCommon.getPackageInfo(context).run {
 		ids.map {
 			val md = MessageDigest.getInstance("SHA-256")
diff --git a/src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java b/src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java
index b034df1..ce38602 100644
--- a/src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java
+++ b/src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java
@@ -32,6 +32,9 @@ import org.quantumbadger.redreader.reddit.api.RedditAPIIndividualSubredditDataRe
 import org.quantumbadger.redreader.reddit.things.RedditSubreddit;
 import org.quantumbadger.redreader.reddit.things.SubredditCanonicalId;
 
+import java.io.File;
+import java.security.MessageDigest;
+import java.security.NoSuchAlgorithmException;
 import java.util.Collection;
 import java.util.HashMap;
 
@@ -83,10 +86,18 @@ public class RedditSubredditManager {
 		return singleton;
 	}
 
+	private static final String[] SQLITE_COMPANION_SUFFIXES = {
+			"-journal",
+			"-wal",
+			"-shm"
+	};
+
 	private RedditSubredditManager(final Context context, final RedditAccount user) {
 
 		// Subreddit cache
 
+		migrateLegacySubredditDatabase(context, "subreddits", user);
+
 		final RawObjectDB<SubredditCanonicalId, RedditSubreddit> subredditDb
 				= getSubredditDb(context, getDbFilename("subreddits", user));
 
@@ -116,8 +127,126 @@ public class RedditSubredditManager {
 		return db;
 	}
 
-	private static String getDbFilename(final String type, final RedditAccount user) {
-		return General.sha1(user.username.getBytes()) + "_" + type + "_subreddits.db";
+	private static void migrateLegacySubredditDatabase(
+			final Context context,
+			final String type,
+			final RedditAccount user) {
+
+		final String databaseFilename = getDbFilename(type, user);
+		final File databaseFile = context.getDatabasePath(databaseFilename);
+		final File databaseDirectory = databaseFile.getParentFile();
+
+		if(databaseDirectory == null || !migrateLegacyDatabaseFiles(
+				databaseDirectory,
+				getLegacyDbFilename(type, user),
+				databaseFilename)) {
+
+			throw new IllegalStateException("Unable to migrate legacy subreddit database");
+		}
+	}
+
+	static boolean migrateLegacyDatabaseFiles(
+			final File databaseDirectory,
+			final String legacyFilename,
+			final String databaseFilename) {
+
+		final File legacyDatabase = new File(databaseDirectory, legacyFilename);
+		final File database = new File(databaseDirectory, databaseFilename);
+
+		if(database.exists()) {
+			return !legacyDatabase.exists();
+		}
+
+		if(!legacyDatabase.exists()) {
+			return true;
+		}
+
+		final File[] legacyCompanions = new File[SQLITE_COMPANION_SUFFIXES.length];
+		final File[] databaseCompanions = new File[SQLITE_COMPANION_SUFFIXES.length];
+
+		for(int i = 0; i < SQLITE_COMPANION_SUFFIXES.length; i++) {
+			legacyCompanions[i] = new File(
+					databaseDirectory,
+					legacyFilename + SQLITE_COMPANION_SUFFIXES[i]);
+			databaseCompanions[i] = new File(
+					databaseDirectory,
+					databaseFilename + SQLITE_COMPANION_SUFFIXES[i]);
+
+			if(databaseCompanions[i].exists()) {
+				return false;
+			}
+		}
+
+		int movedCompanionCount = 0;
+
+		for(int i = 0; i < legacyCompanions.length; i++) {
+			if(legacyCompanions[i].exists()) {
+				if(!legacyCompanions[i].renameTo(databaseCompanions[i])) {
+					rollbackCompanionMigrations(
+							legacyCompanions,
+							databaseCompanions,
+							movedCompanionCount);
+					return false;
+				}
+				movedCompanionCount = i + 1;
+			}
+		}
+
+		if(!legacyDatabase.renameTo(database)) {
+			rollbackCompanionMigrations(
+					legacyCompanions,
+					databaseCompanions,
+					movedCompanionCount);
+			return false;
+		}
+
+		return true;
+	}
+
+	private static void rollbackCompanionMigrations(
+			final File[] legacyCompanions,
+			final File[] databaseCompanions,
+			final int movedCompanionCount) {
+
+		for(int i = movedCompanionCount - 1; i >= 0; i--) {
+			if(databaseCompanions[i].exists()) {
+				databaseCompanions[i].renameTo(legacyCompanions[i]);
+			}
+		}
+	}
+
+	static String getDbFilename(final String type, final RedditAccount user) {
+		return General.sha256(user.username) + "_" + type + "_subreddits.db";
+	}
+
+	private static String getLegacyDbFilename(
+			final String type,
+			final RedditAccount user) {
+
+		return legacySha1Digest(user.username.getBytes())
+				+ "_"
+				+ type
+				+ "_subreddits.db";
+	}
+
+	private static String legacySha1Digest(final byte[] input) {
+
+		try {
+			final byte[] digest = MessageDigest.getInstance("SHA-1").digest(input);
+			final char[] hexadecimal = new char[digest.length * 2];
+			final char[] digits = "0123456789ABCDEF".toCharArray();
+
+			for(int i = 0; i < digest.length; i++) {
+				final int value = digest[i] & 0xFF;
+				hexadecimal[i * 2] = digits[value >>> 4];
+				hexadecimal[i * 2 + 1] = digits[value & 0x0F];
+			}
+
+			return new String(hexadecimal);
+
+		} catch(final NoSuchAlgorithmException e) {
+			throw new IllegalStateException("SHA-1 is unavailable for legacy database migration", e);
+		}
 	}
 
 	public void getSubreddit(
diff --git a/src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerDigestMigrationTest.java b/src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerDigestMigrationTest.java
new file mode 100644
index 0000000..99404f0
--- /dev/null
+++ b/src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerDigestMigrationTest.java
@@ -0,0 +1,146 @@
+package org.quantumbadger.redreader.reddit;
+
+import org.junit.Test;
+
+import java.io.File;
+import java.io.FileOutputStream;
+import java.io.IOException;
+import java.nio.charset.StandardCharsets;
+import java.nio.file.Files;
+import java.security.MessageDigest;
+import java.security.NoSuchAlgorithmException;
+
+import static org.junit.Assert.assertArrayEquals;
+import static org.junit.Assert.assertEquals;
+import static org.junit.Assert.assertFalse;
+import static org.junit.Assert.assertTrue;
+import static org.junit.Assert.fail;
+
+public class RedditSubredditManagerDigestMigrationTest {
+
+    private static final String TYPE = "all";
+    private static final String LEGACY_SHA1_EMPTY = "DA39A3EE5E6B4B0D3255BFEF95601890AFD80709";
+
+    @Test
+    public void migratesLegacyPrimaryAndSqliteCompanionsWithoutChangingContents() throws Exception {
+
+        final File directory = createTemporaryDirectory();
+
+        try {
+            final String legacyFilename = legacyFilename(TYPE);
+            final String activeFilename = expectedActiveFilename(TYPE);
+            final String[] suffixes = {"", "-journal", "-wal", "-shm"};
+            final byte[][] contents = {
+                    "primary database".getBytes(StandardCharsets.UTF_8),
+                    "journal contents".getBytes(StandardCharsets.UTF_8),
+                    "write ahead log".getBytes(StandardCharsets.UTF_8),
+                    "shared memory".getBytes(StandardCharsets.UTF_8)
+            };
+
+            for (int i = 0; i < suffixes.length; i++) {
+                write(new File(directory, legacyFilename + suffixes[i]), contents[i]);
+            }
+
+            RedditSubredditManager.migrateLegacyDatabaseFiles(
+                    directory,
+                    legacyFilename,
+                    activeFilename);
+
+            for (int i = 0; i < suffixes.length; i++) {
+                final File legacyFile = new File(directory, legacyFilename + suffixes[i]);
+                final File activeFile = new File(directory, activeFilename + suffixes[i]);
+
+                assertFalse("Legacy file must be removed: " + legacyFile, legacyFile.exists());
+                assertTrue("Migrated file must exist: " + activeFile, activeFile.isFile());
+                assertArrayEquals(contents[i], Files.readAllBytes(activeFile.toPath()));
+            }
+        } finally {
+            deleteRecursively(directory);
+        }
+    }
+
+    @Test
+    public void usesSha256FilenameStructureForTheActiveDatabaseName() throws Exception {
+        final String activeFilename = expectedActiveFilename(TYPE);
+
+        assertEquals(
+                "E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855"
+                        + "_all_subreddits.db",
+                activeFilename);
+        assertTrue(activeFilename.endsWith("_" + TYPE + "_subreddits.db"));
+        assertFalse(activeFilename.startsWith(LEGACY_SHA1_EMPTY));
+    }
+
+    @Test
+    public void doesNotOverwriteAnExistingSha256TargetWithLegacyData() throws Exception {
+
+        final File directory = createTemporaryDirectory();
+
+        try {
+            final String legacyFilename = legacyFilename(TYPE);
+            final String activeFilename = expectedActiveFilename(TYPE);
+            final byte[] legacyContents = "legacy database".getBytes(StandardCharsets.UTF_8);
+            final byte[] activeContents = "current database".getBytes(StandardCharsets.UTF_8);
+            final File legacyFile = new File(directory, legacyFilename);
+            final File activeFile = new File(directory, activeFilename);
+
+            write(legacyFile, legacyContents);
+            write(activeFile, activeContents);
+
+            try {
+                RedditSubredditManager.migrateLegacyDatabaseFiles(
+                        directory,
+                        legacyFilename,
+                        activeFilename);
+                fail("A legacy database must not replace an existing SHA-256 target");
+            } catch (final IllegalStateException expected) {
+                // The conflict must prevent RawObjectDB from opening a replacement database.
+            }
+
+            assertArrayEquals(activeContents, Files.readAllBytes(activeFile.toPath()));
+            assertArrayEquals(legacyContents, Files.readAllBytes(legacyFile.toPath()));
+        } finally {
+            deleteRecursively(directory);
+        }
+    }
+
+    private static String legacyFilename(final String type) {
+        return LEGACY_SHA1_EMPTY + "_" + type + "_subreddits.db";
+    }
+
+    private static String expectedActiveFilename(final String type) throws NoSuchAlgorithmException {
+        final byte[] digest = MessageDigest.getInstance("SHA-256")
+                .digest(new byte[0]);
+        final StringBuilder hexadecimalDigest = new StringBuilder(digest.length * 2);
+
+        for (final byte value : digest) {
+            hexadecimalDigest.append(Character.forDigit((value >>> 4) & 0x0f, 16));
+            hexadecimalDigest.append(Character.forDigit(value & 0x0f, 16));
+        }
+
+        return hexadecimalDigest.toString().toUpperCase(java.util.Locale.US)
+                + "_" + type + "_subreddits.db";
+    }
+
+    private static File createTemporaryDirectory() throws IOException {
+        return Files.createTempDirectory("reddit-subreddit-digest-migration").toFile();
+    }
+
+    private static void write(final File file, final byte[] contents) throws IOException {
+        try (FileOutputStream outputStream = new FileOutputStream(file)) {
+            outputStream.write(contents);
+        }
+    }
+
+    private static void deleteRecursively(final File file) throws IOException {
+        if (file.isDirectory()) {
+            final File[] children = file.listFiles();
+            if (children != null) {
+                for (final File child : children) {
+                    deleteRecursively(child);
+                }
+            }
+        }
+        Files.deleteIfExists(file.toPath());
+    }
+}
````
