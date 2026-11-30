<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 names for subreddit databases

**Repository:** `QuantumBadger/RedReader`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `d2b58eae2982` |
| Solution revision | `186c0ff9de` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `failed` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is failed; commit hash is missing.

---

## Summary

Today, subreddit cache naming calls SHA-1 through `General.sha1`, and runtime reaches that call. MessageDigestSpec accepts SHA-256, SHA-384, SHA-512, SHA256, SHA384, and SHA512, so SHA-1 is outside its allowed algorithms.

I switched new names to `General.sha256`, retained SHA-1 solely for legacy lookup, and added migration coverage. Existing current data remains authoritative, and required rename failures stop the open path to avoid overwrites.

The digest is part of a stored file's name (src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java:100: return General.sha1(user.username.getBytes()) + "_" + type + "_subreddits.db"), so the change renames existing files to the new name before they are opened instead of leaving them behind.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `MessageDigestSpec` is the rule this code did not satisfy.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [ ] Build validation has not completed successfully (local preview only)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `java.io.File import`

````java
import java.io.File;
import java.util.Collection;
import java.util.HashMap;
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `RedditSubredditManager constructor, cached database lookup, filename derivation, and legacy database migration helper`

````java
	private RedditSubredditManager(final Context context, final RedditAccount user) {

		// Subreddit cache

		final String dbFilename = getDbFilename("subreddits", user);
		migrateLegacyDatabaseFiles(
				context.getDatabasePath(getLegacyDbFilename("subreddits", user)),
				context.getDatabasePath(dbFilename));

		final RawObjectDB<SubredditCanonicalId, RedditSubreddit> subredditDb
				= getSubredditDb(context, dbFilename);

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

	static String getDbFilename(final String type, final RedditAccount user) {
		return General.sha256(user.username.getBytes()) + "_" + type + "_subreddits.db";
	}

	private static String getLegacyDbFilename(final String type, final RedditAccount user) {
		return General.sha1(user.username.getBytes()) + "_" + type + "_subreddits.db";
	}

	static void migrateLegacyDatabaseFiles(
			final File legacyPrimary,
			final File currentPrimary) {

		if(currentPrimary.exists() || !legacyPrimary.exists()) {
			return;
		}

		final File[] legacyFiles = {
				legacyPrimary,
				new File(legacyPrimary.getPath() + "-journal"),
				new File(legacyPrimary.getPath() + "-wal"),
				new File(legacyPrimary.getPath() + "-shm")
		};

		final File[] currentFiles = {
				currentPrimary,
				new File(currentPrimary.getPath() + "-journal"),
				new File(currentPrimary.getPath() + "-wal"),
				new File(currentPrimary.getPath() + "-shm")
		};

		for(int i = 0; i < legacyFiles.length; i++) {
			if(legacyFiles[i].exists() && currentFiles[i].exists()) {
				throw new IllegalStateException(
						"Cannot migrate legacy subreddit database because a current database artifact exists: "
								+ currentFiles[i]);
			}
		}

		final boolean[] movedFiles = new boolean[legacyFiles.length];

		for(int i = 0; i < legacyFiles.length; i++) {
			if(legacyFiles[i].exists()) {
				if(!legacyFiles[i].renameTo(currentFiles[i])) {
					rollbackMovedDatabaseFiles(legacyFiles, currentFiles, movedFiles);
					throw new IllegalStateException(
								"Could not migrate legacy subreddit database artifact: "
										+ legacyFiles[i]);
				}
				movedFiles[i] = true;
			}
		}
	}

	private static void rollbackMovedDatabaseFiles(
			final File[] legacyFiles,
			final File[] currentFiles,
			final boolean[] movedFiles) {

		for(int i = movedFiles.length - 1; i >= 0; i--) {
			if(movedFiles[i]) {
				currentFiles[i].renameTo(legacyFiles[i]);
			}
		}
	}
````

#### `src/test/java/org/quantumbadger/redreader/reddit/RedditSubredditManagerFilenameMigrationTest.java` — `RedditSubredditManager filename derivation and package-visible migration helper`

````java
package org.quantumbadger.redreader.reddit;

import org.junit.After;
import org.junit.Before;
import org.junit.Test;

import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.charset.StandardCharsets;

import static org.junit.Assert.assertArrayEquals;
import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

public class RedditSubredditManagerFilenameMigrationTest {

	private static final String USERNAME = "abc";
	private static final String TYPE = "test";
	private static final String LEGACY_SHA1 = "a9993e364706816aba3e25717850c26c9cd0d89d";
	private static final String CURRENT_SHA256 =
			"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad";

	private File directory;

	@Before
	public void setUp() throws IOException {
		directory = File.createTempFile("subreddit-db-migration", "");
		if( !directory.delete() || !directory.mkdir() ) {
			throw new IOException("Unable to create temporary migration directory");
		}
	}

	@After
	public void tearDown() {
		deleteRecursively(directory);
	}

	@Test
	public void migratesLegacyPrimaryDatabaseWithoutChangingBytes() throws IOException {
		final File legacy = new File(directory, legacyFilename());
		final File current = new File(directory, currentFilename());
		final byte[] databaseBytes = "legacy database".getBytes(StandardCharsets.UTF_8);
		write(legacy, databaseBytes);

		RedditSubredditManager.migrateLegacyDatabaseFiles(legacy, current);

		assertFalse(legacy.exists());
		assertTrue(current.exists());
		assertArrayEquals(databaseBytes, read(current));
	}

	@Test
	public void migratesPresentSqliteSidecarFiles() throws IOException {
		final File legacy = new File(directory, legacyFilename());
		final File current = new File(directory, currentFilename());
		write(legacy, "primary".getBytes(StandardCharsets.UTF_8));

		for( final String suffix : new String[]{"-journal", "-wal", "-shm"} ) {
			write(new File(legacy.getPath() + suffix), suffix.getBytes(StandardCharsets.UTF_8));
		}

		RedditSubredditManager.migrateLegacyDatabaseFiles(legacy, current);

		for( final String suffix : new String[]{"-journal", "-wal", "-shm"} ) {
			final File legacySidecar = new File(legacy.getPath() + suffix);
			final File currentSidecar = new File(current.getPath() + suffix);
			assertFalse(legacySidecar.exists());
			assertTrue(currentSidecar.exists());
			assertArrayEquals(suffix.getBytes(StandardCharsets.UTF_8), read(currentSidecar));
		}
	}

	@Test
	public void currentFilenameUsesSha256Digest() {
		assertEquals(
				CURRENT_SHA256 + "_" + TYPE + "_subreddits.db",
				currentFilename());
		assertFalse(currentFilename().startsWith(LEGACY_SHA1));
	}

	@Test
	public void retainsExistingCurrentPrimaryDatabase() throws IOException {
		final File legacy = new File(directory, legacyFilename());
		final File current = new File(directory, currentFilename());
		final byte[] legacyBytes = "legacy database".getBytes(StandardCharsets.UTF_8);
		final byte[] currentBytes = "current database".getBytes(StandardCharsets.UTF_8);
		write(legacy, legacyBytes);
		write(current, currentBytes);

		RedditSubredditManager.migrateLegacyDatabaseFiles(legacy, current);

		assertTrue(legacy.exists());
		assertArrayEquals(legacyBytes, read(legacy));
		assertArrayEquals(currentBytes, read(current));
	}

	private static String legacyFilename() {
		return LEGACY_SHA1 + "_" + TYPE + "_subreddits.db";
	}

	private static String currentFilename() {
		return CURRENT_SHA256 + "_" + TYPE + "_subreddits.db";
	}

	private static void write(final File file, final byte[] bytes) throws IOException {
		final FileOutputStream output = new FileOutputStream(file);
		try {
			output.write(bytes);
		} finally {
			output.close();
		}
	}

	private static byte[] read(final File file) throws IOException {
		final byte[] bytes = new byte[(int)file.length()];
		final FileInputStream input = new FileInputStream(file);
		try {
			int offset = 0;
			while( offset < bytes.length ) {
				final int count = input.read(bytes, offset, bytes.length - offset);
				if( count < 0 ) {
					throw new IOException("Unexpected end of file");
				}
				offset += count;
			}
			return bytes;
		} finally {
			input.close();
		}
	}

	private static void deleteRecursively(final File file) {
		if( file == null || !file.exists() ) {
			return;
		}

		if( file.isDirectory() ) {
			final File[] children = file.listFiles();
			if( children != null ) {
				for( final File child : children ) {
					deleteRecursively(child);
				}
			}
		}

		file.delete();
	}
}
````

#### `src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java` — `getDbFilename`

````java
	static String getDbFilename(final String type, final RedditAccount user) {
		return General.sha256(user.username) + "_" + type + "_subreddits.db";
	}
````
