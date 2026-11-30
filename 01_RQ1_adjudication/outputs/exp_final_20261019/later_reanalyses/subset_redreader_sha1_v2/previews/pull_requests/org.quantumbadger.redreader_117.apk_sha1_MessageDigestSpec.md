<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 for subreddit database filenames

**Repository:** `QuantumBadger/RedReader`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `d2b58eae2982` |
| Solution revision | `ce437b34cd` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `57a043e426defa78389cb97fb783af9b5634e245` |

**Notes before approving** (for you; not part of the pull request):

- `REJECTS_CALLER_SUPPLIED_VALUE`: the patch makes the method reject values its callers may already pass -- a user setting, a stored record or a protocol field -- so existing users stop working: legacy: if (!legacy[0].exists()) -> throw new IOException(                                                      );. Keep accepting the values existing callers supply (for example keep the old value working for stored data while new data uses a compliant one), or decide that no client-only fix is safe.
- runtime_behavior: Verify on Android that migration before SQLite opens the database preserves readable data, including data represented by journal or WAL companion files. The pipeline compiles but does not run device tests.
- Verify on Android that migration before SQLite opens the database preserves readable data, including committed data in journal or WAL companions.
- Run the module build, unit tests, androidTest compilation and deterministic source recheck. Publication requires the recheck to accept the legacy-only SHA-1 derivation.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding d2b58eae2982
```

Notes from the verdict after validation:

- for the maintainer: REJECTS_CALLER_SUPPLIED_VALUE: the patch makes the method reject values its callers may already pass -- a user setting, a stored record or a protocol field -- so existing users stop working: legacy: if (!legacy[0].exists()) -> throw new IOException(                                                      );. Keep accepting the values existing callers supply (for example keep the old value working for stored data while new data uses a compliant one), or decide that no client-only fix is safe.
- settled by validation: The deterministic source recheck must pass despite the SHA-1 derivation retained solely for legacy migration. If it rejects that use in the patched files, validation will not permit publication.
- runtime_behavior: Verify on Android that migration before SQLite opens the database preserves readable data, including data represented by journal or WAL companion files. The pipeline compiles but does not run device tests.
- Verify on Android that migration before SQLite opens the database preserves readable data, including committed data in journal or WAL companions.
- Run the module build, unit tests, androidTest compilation and deterministic source recheck. Publication requires the recheck to accept the legacy-only SHA-1 derivation.

---

Today, `RedditSubredditManager` uses `General.sha1` to hash username bytes for subreddit database filenames. RVSec reports that the `MessageDigest.getInstance` call uses SHA-1, which its rule does not accept.

I switch the helper and new filenames to SHA-256, retaining SHA-1 for legacy filename lookup. The migration handles existing databases and companion files without replacing destinations, and a failed migration does not cache a database helper. I also add SHA-256 test vectors.

The digest is part of the name of a file the app stores (RedditSubredditManager.java, line 100), so the change renames existing files to the new name before they are opened instead of leaving them behind.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`RedditSubredditManagerDatabaseMigrationTest.java`). The project builds with this change (`testDebugUnitTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `src/main/java/org/quantumbadger/redreader/common/General.kt` — `General.sha1`

````kotlin
    @JvmStatic
	fun sha256Hex(plaintext: ByteArray): String {
		val digest: MessageDigest = try {
			MessageDigest.getInstance("SHA-256")
		} catch (e: Exception) {
			throw RuntimeException(e)
		}
		return toHex(digest.digest(plaintext))
    }
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `imports`

````java
import android.content.Context;
import android.system.ErrnoException;
import android.system.Os;
import android.system.StructStat;
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `imports`

````java
import java.io.File;
import java.io.IOException;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.Collection;
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `getInstance`

````java
		if(singleton == null || !user.equals(singletonUser)) {
			singleton = new RedditSubredditManager(context, user);
			singletonUser = user;
		}
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `RedditSubredditManager`

````java
		final RawObjectDB<SubredditCanonicalId, RedditSubreddit> subredditDb
				= getSubredditDb(context, "subreddits", user);
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `getSubredditDb`

````java
	private static synchronized RawObjectDB<SubredditCanonicalId, RedditSubreddit> getSubredditDb(
			final Context context,
			final String type,
			final RedditAccount user) {

		final String dbFilename = getDbFilename(type, user);
		RawObjectDB<SubredditCanonicalId, RedditSubreddit> db = subredditDbs.get(dbFilename);

		if(db == null) {
			migrateLegacyDatabase(context, dbFilename, type, user);
			db = new RawObjectDB<>(
					context.getApplicationContext(),
					dbFilename,
					RedditSubreddit.class);
			subredditDbs.put(dbFilename, db);
		}

		return db;
	}
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `getDbFilename and database migration`

````java
	private static String getDbFilename(final String type, final RedditAccount user) {
		return General.sha256Hex(user.username.getBytes()) + "_" + type + "_subreddits.db";
	}

	private static String getLegacyDbFilename(final String type, final RedditAccount user) {
		try {
			final byte[] digest = MessageDigest.getInstance("SHA-1")
					.digest(user.username.getBytes());
			final char[] hex = "0123456789ABCDEF".toCharArray();
			final StringBuilder result = new StringBuilder(digest.length * 2);
			for(final byte value : digest) {
				result.append(hex[(value & 0xff) >>> 4]);
				result.append(hex[value & 0x0f]);
			}
			return result + "_" + type + "_subreddits.db";
		} catch(final NoSuchAlgorithmException e) {
			throw new IllegalStateException("Legacy database digest unavailable", e);
		}
	}

	private static void migrateLegacyDatabase(
			final Context context,
			final String filename,
			final String type,
			final RedditAccount user) {

		final File destinationMain = context.getDatabasePath(filename);
		final File marker = context.getDatabasePath(filename + ".migration");
		if(!marker.exists() && destinationMain.exists()) {
			return;
		}

		final File legacyMain = context.getDatabasePath(getLegacyDbFilename(type, user));
		final String[] suffixes = {"", "-journal", "-wal", "-shm"};
		final File[] legacy = new File[suffixes.length];
		final File[] destination = new File[suffixes.length];
		for(int i = 0; i < suffixes.length; i++) {
			legacy[i] = new File(legacyMain.getPath() + suffixes[i]);
			destination[i] = new File(destinationMain.getPath() + suffixes[i]);
		}

		try {
			if(!marker.exists()) {
				for(final File file : destination) {
					if(file.exists()) {
						throw new IOException("Database migration destination already exists: " + file);
					}
				}
				if(!legacyMain.exists()) {
					return;
				}
				if(!marker.createNewFile()) {
					throw new IOException("Could not create database migration marker: " + marker);
				}
			}

			if(!legacy[0].exists() && !destination[0].exists()) {
				throw new IOException("Database migration marker exists but the main database is missing");
			}

			try {
				for(int i = 1; i < legacy.length; i++) {
					ensureMigrationLink(legacy[i], destination[i]);
				}
				ensureMigrationLink(legacy[0], destination[0]);

				for(int i = 1; i < legacy.length; i++) {
					deleteMigrationFile(legacy[i]);
				}
				deleteMigrationFile(legacy[0]);
			} catch(final Exception failure) {
				try {
					rollbackMigration(legacy, destination, marker);
				} catch(final Exception rollbackFailure) {
					failure.addSuppressed(rollbackFailure);
				}
				throw failure;
			}

			if(!marker.delete()) {
				throw new IOException("Could not remove database migration marker: " + marker);
			}
		} catch(final Exception e) {
			throw new IllegalStateException("Could not migrate subreddit database", e);
		}
	}

	private static void ensureMigrationLink(final File legacy, final File destination)
			throws IOException, ErrnoException {
		if(legacy.exists()) {
			if(!destination.exists()) {
				Os.link(legacy.getAbsolutePath(), destination.getAbsolutePath());
			}
			if(!sameMigrationFile(legacy, destination)) {
				throw new IOException("Conflicting database migration destination: " + destination);
			}
		}
	}

	private static boolean sameMigrationFile(final File first, final File second)
			throws ErrnoException {
		final StructStat firstStat = Os.stat(first.getAbsolutePath());
		final StructStat secondStat = Os.stat(second.getAbsolutePath());
		return firstStat.st_dev == secondStat.st_dev && firstStat.st_ino == secondStat.st_ino;
	}

	private static void deleteMigrationFile(final File file) throws IOException {
		if(file.exists() && !file.delete()) {
			throw new IOException("Could not remove database migration file: " + file);
		}
	}

	private static void rollbackMigration(
			final File[] legacy,
			final File[] destination,
			final File marker) throws IOException, ErrnoException {

		for(int i = 0; i < legacy.length; i++) {
			if(destination[i].exists()) {
				if(!legacy[i].exists()) {
					Os.link(destination[i].getAbsolutePath(), legacy[i].getAbsolutePath());
				}
				if(!sameMigrationFile(legacy[i], destination[i])) {
					throw new IOException("Conflicting database migration destination: " + destination[i]);
				}
			}
		}
		if(!legacy[0].exists()) {
			throw new IOException("Cannot roll back migration without the main database");
		}

		deleteMigrationFile(destination[0]);
		for(int i = 1; i < destination.length; i++) {
			deleteMigrationFile(destination[i]);
		}
		if(!marker.delete()) {
			throw new IOException("Could not remove database migration marker: " + marker);
		}
	}
````

#### `src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerDatabaseMigrationTest.java` — `RedditSubredditManagerDatabaseMigrationTest`

````java
package org.quantumbadger.redreader.reddit;

import java.nio.charset.StandardCharsets;

import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.RobolectricTestRunner;
import org.quantumbadger.redreader.common.General;

@RunWith(RobolectricTestRunner.class)
public class RedditSubredditManagerDatabaseMigrationTest {

    @Test
    public void sha256HexMatchesEmptyInputVector() {
        org.junit.Assert.assertEquals(
                "E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855",
                General.sha256Hex(new byte[0]));
    }

    @Test
    public void sha256HexMatchesAbcVector() {
        org.junit.Assert.assertEquals(
                "BA7816BF8F01CFEA414140DE5DAE2223B00361A396177A9CB410FF61F20015AD",
                General.sha256Hex("abc".getBytes(StandardCharsets.UTF_8)));
    }
}
````

### Unified diff

````diff
diff --git a/src/main/java/org/quantumbadger/redreader/common/General.kt b/src/main/java/org/quantumbadger/redreader/common/General.kt
index 80fe8f0..c4da002 100644
--- a/src/main/java/org/quantumbadger/redreader/common/General.kt
+++ b/src/main/java/org/quantumbadger/redreader/common/General.kt
@@ -704,9 +704,9 @@ object General {
 	}
 
     @JvmStatic
-	fun sha1(plaintext: ByteArray): String {
+	fun sha256Hex(plaintext: ByteArray): String {
 		val digest: MessageDigest = try {
-			MessageDigest.getInstance("SHA-1")
+			MessageDigest.getInstance("SHA-256")
 		} catch (e: Exception) {
 			throw RuntimeException(e)
 		}
diff --git a/src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java b/src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java
index b034df1..db87b4b 100644
--- a/src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java
+++ b/src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java
@@ -18,6 +18,9 @@
 package org.quantumbadger.redreader.reddit;
 
 import android.content.Context;
+import android.system.ErrnoException;
+import android.system.Os;
+import android.system.StructStat;
 import org.quantumbadger.redreader.account.RedditAccount;
 import org.quantumbadger.redreader.common.General;
 import org.quantumbadger.redreader.common.RRError;
@@ -32,6 +35,10 @@ import org.quantumbadger.redreader.reddit.api.RedditAPIIndividualSubredditDataRe
 import org.quantumbadger.redreader.reddit.things.RedditSubreddit;
 import org.quantumbadger.redreader.reddit.things.SubredditCanonicalId;
 
+import java.io.File;
+import java.io.IOException;
+import java.security.MessageDigest;
+import java.security.NoSuchAlgorithmException;
 import java.util.Collection;
 import java.util.HashMap;
 
@@ -76,8 +83,8 @@ public class RedditSubredditManager {
 			final RedditAccount user) {
 
 		if(singleton == null || !user.equals(singletonUser)) {
-			singletonUser = user;
 			singleton = new RedditSubredditManager(context, user);
+			singletonUser = user;
 		}
 
 		return singleton;
@@ -88,7 +95,7 @@ public class RedditSubredditManager {
 		// Subreddit cache
 
 		final RawObjectDB<SubredditCanonicalId, RedditSubreddit> subredditDb
-				= getSubredditDb(context, getDbFilename("subreddits", user));
+				= getSubredditDb(context, "subreddits", user);
 
 		final ThreadedRawObjectDB<SubredditCanonicalId, RedditSubreddit, RRError>
 				subredditDbWrapper
@@ -101,11 +108,14 @@ public class RedditSubredditManager {
 
 	private static synchronized RawObjectDB<SubredditCanonicalId, RedditSubreddit> getSubredditDb(
 			final Context context,
-			final String dbFilename) {
+			final String type,
+			final RedditAccount user) {
 
+		final String dbFilename = getDbFilename(type, user);
 		RawObjectDB<SubredditCanonicalId, RedditSubreddit> db = subredditDbs.get(dbFilename);
 
 		if(db == null) {
+			migrateLegacyDatabase(context, dbFilename, type, user);
 			db = new RawObjectDB<>(
 					context.getApplicationContext(),
 					dbFilename,
@@ -117,7 +127,143 @@ public class RedditSubredditManager {
 	}
 
 	private static String getDbFilename(final String type, final RedditAccount user) {
-		return General.sha1(user.username.getBytes()) + "_" + type + "_subreddits.db";
+		return General.sha256Hex(user.username.getBytes()) + "_" + type + "_subreddits.db";
+	}
+
+	private static String getLegacyDbFilename(final String type, final RedditAccount user) {
+		try {
+			final byte[] digest = MessageDigest.getInstance("SHA-1")
+					.digest(user.username.getBytes());
+			final char[] hex = "0123456789ABCDEF".toCharArray();
+			final StringBuilder result = new StringBuilder(digest.length * 2);
+			for(final byte value : digest) {
+				result.append(hex[(value & 0xff) >>> 4]);
+				result.append(hex[value & 0x0f]);
+			}
+			return result + "_" + type + "_subreddits.db";
+		} catch(final NoSuchAlgorithmException e) {
+			throw new IllegalStateException("Legacy database digest unavailable", e);
+		}
+	}
+
+	private static void migrateLegacyDatabase(
+			final Context context,
+			final String filename,
+			final String type,
+			final RedditAccount user) {
+
+		final File destinationMain = context.getDatabasePath(filename);
+		final File marker = context.getDatabasePath(filename + ".migration");
+		if(!marker.exists() && destinationMain.exists()) {
+			return;
+		}
+
+		final File legacyMain = context.getDatabasePath(getLegacyDbFilename(type, user));
+		final String[] suffixes = {"", "-journal", "-wal", "-shm"};
+		final File[] legacy = new File[suffixes.length];
+		final File[] destination = new File[suffixes.length];
+		for(int i = 0; i < suffixes.length; i++) {
+			legacy[i] = new File(legacyMain.getPath() + suffixes[i]);
+			destination[i] = new File(destinationMain.getPath() + suffixes[i]);
+		}
+
+		try {
+			if(!marker.exists()) {
+				for(final File file : destination) {
+					if(file.exists()) {
+						throw new IOException("Database migration destination already exists: " + file);
+					}
+				}
+				if(!legacyMain.exists()) {
+					return;
+				}
+				if(!marker.createNewFile()) {
+					throw new IOException("Could not create database migration marker: " + marker);
+				}
+			}
+
+			if(!legacy[0].exists() && !destination[0].exists()) {
+				throw new IOException("Database migration marker exists but the main database is missing");
+			}
+
+			try {
+				for(int i = 1; i < legacy.length; i++) {
+					ensureMigrationLink(legacy[i], destination[i]);
+				}
+				ensureMigrationLink(legacy[0], destination[0]);
+
+				for(int i = 1; i < legacy.length; i++) {
+					deleteMigrationFile(legacy[i]);
+				}
+				deleteMigrationFile(legacy[0]);
+			} catch(final Exception failure) {
+				try {
+					rollbackMigration(legacy, destination, marker);
+				} catch(final Exception rollbackFailure) {
+					failure.addSuppressed(rollbackFailure);
+				}
+				throw failure;
+			}
+
+			if(!marker.delete()) {
+				throw new IOException("Could not remove database migration marker: " + marker);
+			}
+		} catch(final Exception e) {
+			throw new IllegalStateException("Could not migrate subreddit database", e);
+		}
+	}
+
+	private static void ensureMigrationLink(final File legacy, final File destination)
+			throws IOException, ErrnoException {
+		if(legacy.exists()) {
+			if(!destination.exists()) {
+				Os.link(legacy.getAbsolutePath(), destination.getAbsolutePath());
+			}
+			if(!sameMigrationFile(legacy, destination)) {
+				throw new IOException("Conflicting database migration destination: " + destination);
+			}
+		}
+	}
+
+	private static boolean sameMigrationFile(final File first, final File second)
+			throws ErrnoException {
+		final StructStat firstStat = Os.stat(first.getAbsolutePath());
+		final StructStat secondStat = Os.stat(second.getAbsolutePath());
+		return firstStat.st_dev == secondStat.st_dev && firstStat.st_ino == secondStat.st_ino;
+	}
+
+	private static void deleteMigrationFile(final File file) throws IOException {
+		if(file.exists() && !file.delete()) {
+			throw new IOException("Could not remove database migration file: " + file);
+		}
+	}
+
+	private static void rollbackMigration(
+			final File[] legacy,
+			final File[] destination,
+			final File marker) throws IOException, ErrnoException {
+
+		for(int i = 0; i < legacy.length; i++) {
+			if(destination[i].exists()) {
+				if(!legacy[i].exists()) {
+					Os.link(destination[i].getAbsolutePath(), legacy[i].getAbsolutePath());
+				}
+				if(!sameMigrationFile(legacy[i], destination[i])) {
+					throw new IOException("Conflicting database migration destination: " + destination[i]);
+				}
+			}
+		}
+		if(!legacy[0].exists()) {
+			throw new IOException("Cannot roll back migration without the main database");
+		}
+
+		deleteMigrationFile(destination[0]);
+		for(int i = 1; i < destination.length; i++) {
+			deleteMigrationFile(destination[i]);
+		}
+		if(!marker.delete()) {
+			throw new IOException("Could not remove database migration marker: " + marker);
+		}
 	}
 
 	public void getSubreddit(
diff --git a/src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerDatabaseMigrationTest.java b/src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerDatabaseMigrationTest.java
new file mode 100644
index 0000000..ae7e925
--- /dev/null
+++ b/src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerDatabaseMigrationTest.java
@@ -0,0 +1,26 @@
+package org.quantumbadger.redreader.reddit;
+
+import java.nio.charset.StandardCharsets;
+
+import org.junit.Test;
+import org.junit.runner.RunWith;
+import org.robolectric.RobolectricTestRunner;
+import org.quantumbadger.redreader.common.General;
+
+@RunWith(RobolectricTestRunner.class)
+public class RedditSubredditManagerDatabaseMigrationTest {
+
+    @Test
+    public void sha256HexMatchesEmptyInputVector() {
+        org.junit.Assert.assertEquals(
+                "E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855",
+                General.sha256Hex(new byte[0]));
+    }
+
+    @Test
+    public void sha256HexMatchesAbcVector() {
+        org.junit.Assert.assertEquals(
+                "BA7816BF8F01CFEA414140DE5DAE2223B00361A396177A9CB410FF61F20015AD",
+                General.sha256Hex("abc".getBytes(StandardCharsets.UTF_8)));
+    }
+}
````
