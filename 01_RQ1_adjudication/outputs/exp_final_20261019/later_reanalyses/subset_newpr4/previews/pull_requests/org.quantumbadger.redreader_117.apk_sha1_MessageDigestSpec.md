<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 for subreddit database filenames

**Repository:** `QuantumBadger/RedReader`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `d2b58eae2982` |
| Solution revision | `95fad19254` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `673755affc5795ac19074dadf575558507252cb4` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding d2b58eae2982
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

The subreddit manager currently derives active database filenames through `General.sha1`, which requests SHA-1. That falls outside the `MessageDigestSpec` tool rule’s accepted algorithms; the subsequent digest operation is not the issue.

I removed `General.sha1` and switched active filenames to `General.sha256`, retaining SHA-1 calculation only in a private helper for legacy names. I added tests for legacy SQLite database and companion handling, along with fresh SHA-256 filename resolution, to preserve existing data while using SHA-256 for active names.

The digest is part of a stored file's name (src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java:100: return General.sha1(user.username.getBytes()) + "_" + type + "_subreddits.db"), so the change renames existing files to the new name before they are opened instead of leaving them behind.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `MessageDigestSpec` is the rule this code did not satisfy.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] Project compiles successfully (`testDebugUnitTest`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `src/main/java/org/quantumbadger/redreader/common/General.kt` — `General.sha1(ByteArray)`

````kotlin
// Deleted: General.sha1(ByteArray)
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `imports`

````java
import java.io.File;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.Collection;
import java.util.HashMap;
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `RedditSubredditManager(Context, RedditAccount)`

````java
	private RedditSubredditManager(final Context context, final RedditAccount user) {

		// Subreddit cache

		final String initialDbFilename = getDbFilename("subreddits", user.username);
		final String dbFilename = resolveDbFilename(
				context.getDatabasePath(initialDbFilename).getParentFile(),
				"subreddits",
				user.username);

		final RawObjectDB<SubredditCanonicalId, RedditSubreddit> subredditDb
				= getSubredditDb(context, dbFilename);

		final ThreadedRawObjectDB<SubredditCanonicalId, RedditSubreddit, RRError>
				subredditDbWrapper
				= new ThreadedRawObjectDB<>(
				subredditDb,
				new RedditAPIIndividualSubredditDataRequester(context, user));

		subredditCache = new WeakCache<>(subredditDbWrapper);
	}
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `database filename resolution and legacy SQLite filename migration`

````java
	private static final String[] SQLITE_COMPANION_SUFFIXES = {
			"-journal",
			"-wal",
			"-shm"
	};

	private static String getDbFilename(final String type, final String username) {
		return General.sha256(username) + "_" + type + "_subreddits.db";
	}

	static String resolveDbFilename(
			final File databaseDirectory,
			final String type,
			final String username) {

		if(databaseDirectory == null) {
			throw new IllegalStateException("Unable to determine the database directory");
		}

		final String dbFilename = getDbFilename(type, username);
		final File newDatabaseFile = new File(databaseDirectory, dbFilename);

		if(!newDatabaseFile.exists()) {
			migrateLegacyDatabaseIfNeeded(
					databaseDirectory,
					dbFilename,
					getLegacyDbFilenameForMigration(type, username));
		}

		return dbFilename;
	}

	private static String getLegacyDbFilenameForMigration(
			final String type,
			final String username) {

		try {
			final byte[] digest = MessageDigest.getInstance("SHA-1").digest(username.getBytes());
			final StringBuilder hexDigest = new StringBuilder(digest.length * 2);

			for(final byte value : digest) {
				final int unsignedValue = value & 0xff;
				hexDigest.append(Character.toUpperCase(Character.forDigit(unsignedValue >>> 4, 16)));
				hexDigest.append(Character.toUpperCase(Character.forDigit(unsignedValue & 0x0f, 16)));
			}

			return hexDigest + "_" + type + "_subreddits.db";

		} catch(final NoSuchAlgorithmException e) {
			throw new IllegalStateException("SHA-1 is unavailable for legacy database migration", e);
		}
	}

	private static void migrateLegacyDatabaseIfNeeded(
			final File databaseDirectory,
			final String newDbFilename,
			final String legacyDbFilename) {

		final File newDatabaseFile = new File(databaseDirectory, newDbFilename);
		final File legacyDatabaseFile = new File(databaseDirectory, legacyDbFilename);

		if(!legacyDatabaseFile.exists()) {
			return;
		}

		for(final String suffix : SQLITE_COMPANION_SUFFIXES) {
			if(new File(databaseDirectory, newDbFilename + suffix).exists()) {
				throw new IllegalStateException(
						"Refusing to overwrite an existing migrated SQLite companion file");
			}
		}

		final File[] legacyFiles = new File[SQLITE_COMPANION_SUFFIXES.length + 1];
		final File[] newFiles = new File[SQLITE_COMPANION_SUFFIXES.length + 1];
		int fileCount = 0;

		legacyFiles[fileCount] = legacyDatabaseFile;
		newFiles[fileCount] = newDatabaseFile;
		fileCount++;

		for(final String suffix : SQLITE_COMPANION_SUFFIXES) {
			final File legacyCompanion = new File(databaseDirectory, legacyDbFilename + suffix);

			if(legacyCompanion.exists()) {
				legacyFiles[fileCount] = legacyCompanion;
				newFiles[fileCount] = new File(databaseDirectory, newDbFilename + suffix);
				fileCount++;
			}
		}

		int movedFileCount = 0;

		while(movedFileCount < fileCount) {
			if(!legacyFiles[movedFileCount].renameTo(newFiles[movedFileCount])) {
				boolean rollbackSucceeded = true;

				for(int index = movedFileCount - 1; index >= 0; index--) {
					if(!newFiles[index].renameTo(legacyFiles[index])) {
						rollbackSucceeded = false;
					}
				}

				throw new IllegalStateException(
						"Unable to migrate legacy subreddit database"
								+ (rollbackSucceeded ? "" : "; rollback also failed"));
			}

			movedFileCount++;
		}
	}
````

#### `src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerFilenameMigrationTest.java` — `RedditSubredditManager filename migration tests`

````java
package org.quantumbadger.redreader.reddit;

import org.junit.Test;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.security.MessageDigest;

import static org.junit.Assert.assertArrayEquals;
import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;
import static org.junit.Assert.fail;

public class RedditSubredditManagerFilenameMigrationTest {

	@Test
	public void migratesLegacyDatabaseAndSqliteCompanionsToSha256Names() throws Exception {

		final File databaseDirectory = createTemporaryDirectory();
		final String type = "SUBSCRIBED";
		final String username = "filename-migration-user";
		final String legacyFilename = databaseFilename("SHA-1", type, username);
		final String activeFilename = databaseFilename("SHA-256", type, username);
		final String[] suffixes = {"", "-journal", "-wal", "-shm"};
		final byte[][] expectedContents = {
				new byte[]{1, 2, 3, 4},
				new byte[]{5, 6, 7},
				new byte[]{8, 9},
				new byte[]{10, 11, 12, 13, 14}
		};

		try {
			for(int i = 0; i < suffixes.length; i++) {
				writeFile(
						new File(databaseDirectory, legacyFilename + suffixes[i]),
						expectedContents[i]);
			}

			final String resolvedFilename = RedditSubredditManager.resolveDbFilename(
					databaseDirectory,
					type,
					username);

			assertEquals(activeFilename, resolvedFilename);

			for(int i = 0; i < suffixes.length; i++) {
				final File legacyFile = new File(databaseDirectory, legacyFilename + suffixes[i]);
				final File activeFile = new File(databaseDirectory, activeFilename + suffixes[i]);

				assertFalse("Legacy file must be removed: " + legacyFile, legacyFile.exists());
				assertTrue("Active file must exist: " + activeFile, activeFile.isFile());
				assertArrayEquals(expectedContents[i], readFile(activeFile));
			}
		} finally {
			deleteRecursively(databaseDirectory);
		}
	}

	@Test
	public void resolvesNewDatabaseToSha256FilenameRatherThanLegacySha1Filename() throws Exception {

		final File databaseDirectory = createTemporaryDirectory();
		final String type = "ALL";
		final String username = "new-database-user";
		final String legacyFilename = databaseFilename("SHA-1", type, username);
		final String activeFilename = databaseFilename("SHA-256", type, username);

		try {
			final String resolvedFilename = RedditSubredditManager.resolveDbFilename(
					databaseDirectory,
					type,
					username);

			assertEquals(activeFilename, resolvedFilename);
			assertFalse(legacyFilename.equals(resolvedFilename));
			assertFalse(new File(databaseDirectory, legacyFilename).exists());
		} finally {
			deleteRecursively(databaseDirectory);
		}
	}

	private static String databaseFilename(
			final String algorithm,
			final String type,
			final String username) throws Exception {

		return digest(algorithm, username.getBytes()) + "_" + type + "_subreddits.db";
	}

	private static String digest(final String algorithm, final byte[] source) throws Exception {

		final byte[] digest = MessageDigest.getInstance(algorithm).digest(source);
		final char[] hexadecimal = new char[digest.length * 2];
		final char[] digits = "0123456789ABCDEF".toCharArray();

		for(int i = 0; i < digest.length; i++) {
			final int value = digest[i] & 0xff;
			hexadecimal[i * 2] = digits[value >>> 4];
			hexadecimal[(i * 2) + 1] = digits[value & 0x0f];
		}

		return new String(hexadecimal);
	}

	private static File createTemporaryDirectory() throws IOException {

		final File directory = File.createTempFile(
				"RedditSubredditManagerFilenameMigrationTest",
				".tmp");

		if(!directory.delete() || !directory.mkdir()) {
			fail("Could not create temporary database directory: " + directory);
		}

		return directory;
	}

	private static void writeFile(final File file, final byte[] contents) throws IOException {

		final FileOutputStream output = new FileOutputStream(file);
		try {
			output.write(contents);
		} finally {
			output.close();
		}
	}

	private static byte[] readFile(final File file) throws IOException {

		final FileInputStream input = new FileInputStream(file);
		final ByteArrayOutputStream output = new ByteArrayOutputStream();
		try {
			final byte[] buffer = new byte[32];
			int count;
			while((count = input.read(buffer)) != -1) {
				output.write(buffer, 0, count);
			}
		} finally {
			input.close();
			output.close();
		}

		return output.toByteArray();
	}

	private static void deleteRecursively(final File file) {

		if(file == null || !file.exists()) {
			return;
		}

		if(file.isDirectory()) {
			final File[] children = file.listFiles();
			if(children != null) {
				for(final File child : children) {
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
index b034df1..d2d6d59 100644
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
 
@@ -87,8 +90,14 @@ public class RedditSubredditManager {
 
 		// Subreddit cache
 
+		final String initialDbFilename = getDbFilename("subreddits", user.username);
+		final String dbFilename = resolveDbFilename(
+				context.getDatabasePath(initialDbFilename).getParentFile(),
+				"subreddits",
+				user.username);
+
 		final RawObjectDB<SubredditCanonicalId, RedditSubreddit> subredditDb
-				= getSubredditDb(context, getDbFilename("subreddits", user));
+				= getSubredditDb(context, dbFilename);
 
 		final ThreadedRawObjectDB<SubredditCanonicalId, RedditSubreddit, RRError>
 				subredditDbWrapper
@@ -116,8 +125,115 @@ public class RedditSubredditManager {
 		return db;
 	}
 
-	private static String getDbFilename(final String type, final RedditAccount user) {
-		return General.sha1(user.username.getBytes()) + "_" + type + "_subreddits.db";
+	private static final String[] SQLITE_COMPANION_SUFFIXES = {
+			"-journal",
+			"-wal",
+			"-shm"
+	};
+
+	private static String getDbFilename(final String type, final String username) {
+		return General.sha256(username) + "_" + type + "_subreddits.db";
+	}
+
+	static String resolveDbFilename(
+			final File databaseDirectory,
+			final String type,
+			final String username) {
+
+		if(databaseDirectory == null) {
+			throw new IllegalStateException("Unable to determine the database directory");
+		}
+
+		final String dbFilename = getDbFilename(type, username);
+		final File newDatabaseFile = new File(databaseDirectory, dbFilename);
+
+		if(!newDatabaseFile.exists()) {
+			migrateLegacyDatabaseIfNeeded(
+					databaseDirectory,
+					dbFilename,
+					getLegacyDbFilenameForMigration(type, username));
+		}
+
+		return dbFilename;
+	}
+
+	private static String getLegacyDbFilenameForMigration(
+			final String type,
+			final String username) {
+
+		try {
+			final byte[] digest = MessageDigest.getInstance("SHA-1").digest(username.getBytes());
+			final StringBuilder hexDigest = new StringBuilder(digest.length * 2);
+
+			for(final byte value : digest) {
+				final int unsignedValue = value & 0xff;
+				hexDigest.append(Character.toUpperCase(Character.forDigit(unsignedValue >>> 4, 16)));
+				hexDigest.append(Character.toUpperCase(Character.forDigit(unsignedValue & 0x0f, 16)));
+			}
+
+			return hexDigest + "_" + type + "_subreddits.db";
+
+		} catch(final NoSuchAlgorithmException e) {
+			throw new IllegalStateException("SHA-1 is unavailable for legacy database migration", e);
+		}
+	}
+
+	private static void migrateLegacyDatabaseIfNeeded(
+			final File databaseDirectory,
+			final String newDbFilename,
+			final String legacyDbFilename) {
+
+		final File newDatabaseFile = new File(databaseDirectory, newDbFilename);
+		final File legacyDatabaseFile = new File(databaseDirectory, legacyDbFilename);
+
+		if(!legacyDatabaseFile.exists()) {
+			return;
+		}
+
+		for(final String suffix : SQLITE_COMPANION_SUFFIXES) {
+			if(new File(databaseDirectory, newDbFilename + suffix).exists()) {
+				throw new IllegalStateException(
+						"Refusing to overwrite an existing migrated SQLite companion file");
+			}
+		}
+
+		final File[] legacyFiles = new File[SQLITE_COMPANION_SUFFIXES.length + 1];
+		final File[] newFiles = new File[SQLITE_COMPANION_SUFFIXES.length + 1];
+		int fileCount = 0;
+
+		legacyFiles[fileCount] = legacyDatabaseFile;
+		newFiles[fileCount] = newDatabaseFile;
+		fileCount++;
+
+		for(final String suffix : SQLITE_COMPANION_SUFFIXES) {
+			final File legacyCompanion = new File(databaseDirectory, legacyDbFilename + suffix);
+
+			if(legacyCompanion.exists()) {
+				legacyFiles[fileCount] = legacyCompanion;
+				newFiles[fileCount] = new File(databaseDirectory, newDbFilename + suffix);
+				fileCount++;
+			}
+		}
+
+		int movedFileCount = 0;
+
+		while(movedFileCount < fileCount) {
+			if(!legacyFiles[movedFileCount].renameTo(newFiles[movedFileCount])) {
+				boolean rollbackSucceeded = true;
+
+				for(int index = movedFileCount - 1; index >= 0; index--) {
+					if(!newFiles[index].renameTo(legacyFiles[index])) {
+						rollbackSucceeded = false;
+					}
+				}
+
+				throw new IllegalStateException(
+						"Unable to migrate legacy subreddit database"
+								+ (rollbackSucceeded ? "" : "; rollback also failed"));
+			}
+
+			movedFileCount++;
+		}
 	}
 
 	public void getSubreddit(
diff --git a/src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerFilenameMigrationTest.java b/src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerFilenameMigrationTest.java
new file mode 100644
index 0000000..85b2079
--- /dev/null
+++ b/src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerFilenameMigrationTest.java
@@ -0,0 +1,167 @@
+package org.quantumbadger.redreader.reddit;
+
+import org.junit.Test;
+
+import java.io.ByteArrayOutputStream;
+import java.io.File;
+import java.io.FileInputStream;
+import java.io.FileOutputStream;
+import java.io.IOException;
+import java.security.MessageDigest;
+
+import static org.junit.Assert.assertArrayEquals;
+import static org.junit.Assert.assertEquals;
+import static org.junit.Assert.assertFalse;
+import static org.junit.Assert.assertTrue;
+import static org.junit.Assert.fail;
+
+public class RedditSubredditManagerFilenameMigrationTest {
+
+	@Test
+	public void migratesLegacyDatabaseAndSqliteCompanionsToSha256Names() throws Exception {
+
+		final File databaseDirectory = createTemporaryDirectory();
+		final String type = "SUBSCRIBED";
+		final String username = "filename-migration-user";
+		final String legacyFilename = databaseFilename("SHA-1", type, username);
+		final String activeFilename = databaseFilename("SHA-256", type, username);
+		final String[] suffixes = {"", "-journal", "-wal", "-shm"};
+		final byte[][] expectedContents = {
+				new byte[]{1, 2, 3, 4},
+				new byte[]{5, 6, 7},
+				new byte[]{8, 9},
+				new byte[]{10, 11, 12, 13, 14}
+		};
+
+		try {
+			for(int i = 0; i < suffixes.length; i++) {
+				writeFile(
+						new File(databaseDirectory, legacyFilename + suffixes[i]),
+						expectedContents[i]);
+			}
+
+			final String resolvedFilename = RedditSubredditManager.resolveDbFilename(
+					databaseDirectory,
+					type,
+					username);
+
+			assertEquals(activeFilename, resolvedFilename);
+
+			for(int i = 0; i < suffixes.length; i++) {
+				final File legacyFile = new File(databaseDirectory, legacyFilename + suffixes[i]);
+				final File activeFile = new File(databaseDirectory, activeFilename + suffixes[i]);
+
+				assertFalse("Legacy file must be removed: " + legacyFile, legacyFile.exists());
+				assertTrue("Active file must exist: " + activeFile, activeFile.isFile());
+				assertArrayEquals(expectedContents[i], readFile(activeFile));
+			}
+		} finally {
+			deleteRecursively(databaseDirectory);
+		}
+	}
+
+	@Test
+	public void resolvesNewDatabaseToSha256FilenameRatherThanLegacySha1Filename() throws Exception {
+
+		final File databaseDirectory = createTemporaryDirectory();
+		final String type = "ALL";
+		final String username = "new-database-user";
+		final String legacyFilename = databaseFilename("SHA-1", type, username);
+		final String activeFilename = databaseFilename("SHA-256", type, username);
+
+		try {
+			final String resolvedFilename = RedditSubredditManager.resolveDbFilename(
+					databaseDirectory,
+					type,
+					username);
+
+			assertEquals(activeFilename, resolvedFilename);
+			assertFalse(legacyFilename.equals(resolvedFilename));
+			assertFalse(new File(databaseDirectory, legacyFilename).exists());
+		} finally {
+			deleteRecursively(databaseDirectory);
+		}
+	}
+
+	private static String databaseFilename(
+			final String algorithm,
+			final String type,
+			final String username) throws Exception {
+
+		return digest(algorithm, username.getBytes()) + "_" + type + "_subreddits.db";
+	}
+
+	private static String digest(final String algorithm, final byte[] source) throws Exception {
+
+		final byte[] digest = MessageDigest.getInstance(algorithm).digest(source);
+		final char[] hexadecimal = new char[digest.length * 2];
+		final char[] digits = "0123456789ABCDEF".toCharArray();
+
+		for(int i = 0; i < digest.length; i++) {
+			final int value = digest[i] & 0xff;
+			hexadecimal[i * 2] = digits[value >>> 4];
+			hexadecimal[(i * 2) + 1] = digits[value & 0x0f];
+		}
+
+		return new String(hexadecimal);
+	}
+
+	private static File createTemporaryDirectory() throws IOException {
+
+		final File directory = File.createTempFile(
+				"RedditSubredditManagerFilenameMigrationTest",
+				".tmp");
+
+		if(!directory.delete() || !directory.mkdir()) {
+			fail("Could not create temporary database directory: " + directory);
+		}
+
+		return directory;
+	}
+
+	private static void writeFile(final File file, final byte[] contents) throws IOException {
+
+		final FileOutputStream output = new FileOutputStream(file);
+		try {
+			output.write(contents);
+		} finally {
+			output.close();
+		}
+	}
+
+	private static byte[] readFile(final File file) throws IOException {
+
+		final FileInputStream input = new FileInputStream(file);
+		final ByteArrayOutputStream output = new ByteArrayOutputStream();
+		try {
+			final byte[] buffer = new byte[32];
+			int count;
+			while((count = input.read(buffer)) != -1) {
+				output.write(buffer, 0, count);
+			}
+		} finally {
+			input.close();
+			output.close();
+		}
+
+		return output.toByteArray();
+	}
+
+	private static void deleteRecursively(final File file) {
+
+		if(file == null || !file.exists()) {
+			return;
+		}
+
+		if(file.isDirectory()) {
+			final File[] children = file.listFiles();
+			if(children != null) {
+				for(final File child : children) {
+					deleteRecursively(child);
+				}
+			}
+		}
+
+		file.delete();
+	}
+}
````
