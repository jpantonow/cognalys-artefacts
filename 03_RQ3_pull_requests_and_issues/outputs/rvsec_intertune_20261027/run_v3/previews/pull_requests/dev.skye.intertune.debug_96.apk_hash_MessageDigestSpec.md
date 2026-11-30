<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 for artwork cache filenames

**Repository:** `ItzSkyeYT/InterTune`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2526b837d70c` |
| Solution revision | `826229d52d` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `d11c834435cb0c7dc64a5cfc17b40cfe5d7b860a` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 2526b837d70c
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found `WidgetStore.hash` passing `SHA-1` directly to `MessageDigest` for truncated artwork cache names. That does not meet the MessageDigestSpec usage rule: it accepts SHA-256, SHA-384, SHA-512, SHA256, SHA384, and SHA512.

I replaced the normal derivation with SHA-256 and route both artwork variants through a resolver. I also normalize snapshot artwork paths during reads and writes. The explicitly named legacy SHA-1 derivation supports migration; if a rename fails, lookup continues using it, while an existing SHA-256 file takes precedence without changing the legacy file.

The digest is part of a stored file's name (app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt:161: hash(id)}_${px}c.png") /** * Artwork made from the stored address because the cover at its size could not be had, which * means no connection. The name every artwork file had before, so the ones alrea), so the change renames existing files to the new name before they are opened instead of leaving them behind.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:app:assembleCoreDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt` — `read`

````kotlin
    suspend fun read(context: Context): WidgetSnapshot = withContext(Dispatchers.IO) {
        runCatching {
            val snapshot = WidgetCodec.decode(file(context).takeIf { it.exists() }?.readText())
            migrateArtworkPaths(context, snapshot)
        }.getOrDefault(WidgetSnapshot())
    }
````

#### `app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt` — `artFile, lesserArtFile, bigArtPath, artwork snapshot path migration`

````kotlin
    /**
     * The file a song's artwork is kept in at [px]: the cover fetched at that size.
     *
     * The "c" is there because files without it exist on every phone that had a widget before: they
     * were made from the address the song is stored with, a 120 pixel thumbnail for most songs,
     * scaled up to the size in their name. Under the old name they would be taken for the real
     * thing and never replaced.
     */
    private fun artFile(context: Context, id: String, px: Int) =
        resolveArtworkFile(artDir(context), id, px, isCover = true)

    /**
     * Artwork made from the stored address because the cover at its size could not be had, which
     * means no connection. The name every artwork file had before, so the ones already on the phone
     * are found here and serve as exactly that.
     */
    private fun lesserArtFile(context: Context, id: String, px: Int) =
        resolveArtworkFile(artDir(context), id, px, isCover = false)

    private fun bigArtPath(context: Context, id: String) = artFile(context, id, ART_BIG_PX).absolutePath

    /**
     * Updates snapshot paths that name one of the legacy artwork variants. This must happen before
     * decoding or writing a snapshot: otherwise prune could regard a renamed SHA-256 file as unused
     * because the snapshot still held its former SHA-1 path.
     */
    private fun migrateArtworkPaths(context: Context, snapshot: WidgetSnapshot): WidgetSnapshot = snapshot.copy(
        nowPlaying = snapshot.nowPlaying?.withMigratedArtworkPath(context),
        picks = snapshot.picks.map { it.withMigratedArtworkPath(context) },
        forgotten = snapshot.forgotten.map { it.withMigratedArtworkPath(context) },
        keepListening = snapshot.keepListening.map { it.withMigratedArtworkPath(context) },
        recent = snapshot.recent.map { it.withMigratedArtworkPath(context) },
    )

    private fun WidgetSong.withMigratedArtworkPath(context: Context): WidgetSong =
        copy(artPath = artPath?.let { resolveSnapshotArtworkPath(context, id, it) })

    private fun resolveSnapshotArtworkPath(context: Context, id: String, path: String): String {
        val directory = artDir(context)
        for (px in listOf(ART_BIG_PX, ART_NOW_PX, ART_PICK_PX)) {
            for (isCover in listOf(true, false)) {
                val current = currentArtworkFile(directory, id, px, isCover)
                val legacy = legacyArtworkFile(directory, id, px, isCover)
                if (path == current.absolutePath || path == legacy.absolutePath) {
                    return resolveArtworkFile(directory, id, px, isCover).absolutePath
                }
            }
        }
        return path
    }
````

#### `app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt` — `write`

````kotlin
    private suspend fun write(context: Context, snapshot: WidgetSnapshot) = withContext(Dispatchers.IO) {
        val migratedSnapshot = migrateArtworkPaths(context, snapshot)
        runCatching {
            // Written beside the real file and moved over it, because the launcher can read this
            // at any moment and half a snapshot is worse than a stale one.
            val tmp = File(dir(context), "snapshot.tmp")
            tmp.writeText(WidgetCodec.encode(migratedSnapshot))
            tmp.renameTo(file(context))
        }.onFailure { Log.w(TAG, "Could not write the widget snapshot", it) }
        // The flow is what a widget already on screen is watching; the file is for the next time
        // the process starts from nothing.
        _drawn.value = decoded(context, migratedSnapshot)
    }
````

#### `app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt` — `hash`

````kotlin
// Deleted: hash
````

#### `app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt` — `resolveArtworkFile and filename digest helpers`

````kotlin
/**
 * Resolves an artwork cache file to its governed SHA-256 name. When only its corresponding legacy
 * SHA-1 file exists, it is renamed before use. A failed rename keeps the legacy file usable, and a
 * pre-existing current file always wins without altering the legacy file.
 *
 * Internal for focused filesystem migration tests; all production artwork path construction goes
 * through WidgetStore's artFile and lesserArtFile helpers.
 */
internal fun resolveArtworkFile(artworkDirectory: File, id: String, px: Int, isCover: Boolean): File {
    val current = currentArtworkFile(artworkDirectory, id, px, isCover)
    val legacy = legacyArtworkFile(artworkDirectory, id, px, isCover)
    return when {
        current.exists() -> current
        !legacy.exists() -> current
        legacy.renameTo(current) -> current
        else -> legacy
    }
}

private fun currentArtworkFile(artworkDirectory: File, id: String, px: Int, isCover: Boolean): File =
    File(artworkDirectory, artworkFilename(sha256FilenamePrefix(id), px, isCover))

private fun legacyArtworkFile(artworkDirectory: File, id: String, px: Int, isCover: Boolean): File =
    File(artworkDirectory, artworkFilename(legacySha1FilenamePrefix(id), px, isCover))

private fun artworkFilename(prefix: String, px: Int, isCover: Boolean): String =
    "${prefix}_${px}${if (isCover) "c" else ""}.png"

private fun sha256FilenamePrefix(id: String): String =
    MessageDigest.getInstance("SHA-256").digest(id.toByteArray()).joinToString("") { "%02x".format(it) }.take(16)

private fun legacySha1FilenamePrefix(id: String): String =
    MessageDigest.getInstance("SHA-1").digest(id.toByteArray()).joinToString("") { "%02x".format(it) }.take(16)

internal fun shouldFetchArt(same: Boolean, missing: Boolean, songId: String, lastAttempt: String?): Boolean =
    missing && (!same || lastAttempt != songId)
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt b/app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt
index a63322b..fc080d5 100644
--- a/app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt
+++ b/app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt
@@ -126,8 +126,10 @@ object WidgetStore {
     }.getOrDefault(false)
 
     suspend fun read(context: Context): WidgetSnapshot = withContext(Dispatchers.IO) {
-        runCatching { WidgetCodec.decode(file(context).takeIf { it.exists() }?.readText()) }
-            .getOrDefault(WidgetSnapshot())
+        runCatching {
+            val snapshot = WidgetCodec.decode(file(context).takeIf { it.exists() }?.readText())
+            migrateArtworkPaths(context, snapshot)
+        }.getOrDefault(WidgetSnapshot())
     }
 
     /** What to draw right now: the flow if this process has it, else the file. */
@@ -158,28 +160,61 @@ object WidgetStore {
      * scaled up to the size in their name. Under the old name they would be taken for the real
      * thing and never replaced.
      */
-    private fun artFile(context: Context, id: String, px: Int) = File(artDir(context), "${hash(id)}_${px}c.png")
+    private fun artFile(context: Context, id: String, px: Int) =
+        resolveArtworkFile(artDir(context), id, px, isCover = true)
 
     /**
      * Artwork made from the stored address because the cover at its size could not be had, which
      * means no connection. The name every artwork file had before, so the ones already on the phone
      * are found here and serve as exactly that.
      */
-    private fun lesserArtFile(context: Context, id: String, px: Int) = File(artDir(context), "${hash(id)}_$px.png")
+    private fun lesserArtFile(context: Context, id: String, px: Int) =
+        resolveArtworkFile(artDir(context), id, px, isCover = false)
 
     private fun bigArtPath(context: Context, id: String) = artFile(context, id, ART_BIG_PX).absolutePath
 
+    /**
+     * Updates snapshot paths that name one of the legacy artwork variants. This must happen before
+     * decoding or writing a snapshot: otherwise prune could regard a renamed SHA-256 file as unused
+     * because the snapshot still held its former SHA-1 path.
+     */
+    private fun migrateArtworkPaths(context: Context, snapshot: WidgetSnapshot): WidgetSnapshot = snapshot.copy(
+        nowPlaying = snapshot.nowPlaying?.withMigratedArtworkPath(context),
+        picks = snapshot.picks.map { it.withMigratedArtworkPath(context) },
+        forgotten = snapshot.forgotten.map { it.withMigratedArtworkPath(context) },
+        keepListening = snapshot.keepListening.map { it.withMigratedArtworkPath(context) },
+        recent = snapshot.recent.map { it.withMigratedArtworkPath(context) },
+    )
+
+    private fun WidgetSong.withMigratedArtworkPath(context: Context): WidgetSong =
+        copy(artPath = artPath?.let { resolveSnapshotArtworkPath(context, id, it) })
+
+    private fun resolveSnapshotArtworkPath(context: Context, id: String, path: String): String {
+        val directory = artDir(context)
+        for (px in listOf(ART_BIG_PX, ART_NOW_PX, ART_PICK_PX)) {
+            for (isCover in listOf(true, false)) {
+                val current = currentArtworkFile(directory, id, px, isCover)
+                val legacy = legacyArtworkFile(directory, id, px, isCover)
+                if (path == current.absolutePath || path == legacy.absolutePath) {
+                    return resolveArtworkFile(directory, id, px, isCover).absolutePath
+                }
+            }
+        }
+        return path
+    }
+
     private suspend fun write(context: Context, snapshot: WidgetSnapshot) = withContext(Dispatchers.IO) {
+        val migratedSnapshot = migrateArtworkPaths(context, snapshot)
         runCatching {
             // Written beside the real file and moved over it, because the launcher can read this
             // at any moment and half a snapshot is worse than a stale one.
             val tmp = File(dir(context), "snapshot.tmp")
-            tmp.writeText(WidgetCodec.encode(snapshot))
+            tmp.writeText(WidgetCodec.encode(migratedSnapshot))
             tmp.renameTo(file(context))
         }.onFailure { Log.w(TAG, "Could not write the widget snapshot", it) }
         // The flow is what a widget already on screen is watching; the file is for the next time
         // the process starts from nothing.
-        _drawn.value = decoded(context, snapshot)
+        _drawn.value = decoded(context, migratedSnapshot)
     }
 
     /** What is playing at the moment the snapshot is written. */
@@ -577,8 +612,6 @@ object WidgetStore {
             .forEach { it.delete() }
     }.getOrDefault(Unit)
 
-    private fun hash(id: String): String =
-        MessageDigest.getInstance("SHA-1").digest(id.toByteArray()).joinToString("") { "%02x".format(it) }.take(16)
 }
 
 /** How a broadcast receiver, which Hilt does not inject into here, reaches the one database. */
@@ -594,6 +627,40 @@ interface WidgetEntryPoint {
  * tried in this process. Kept apart from [WidgetStore.setNowPlaying] so the once per song limit is
  * tested without a real file, a fetch, or the lock.
  */
+/**
+ * Resolves an artwork cache file to its governed SHA-256 name. When only its corresponding legacy
+ * SHA-1 file exists, it is renamed before use. A failed rename keeps the legacy file usable, and a
+ * pre-existing current file always wins without altering the legacy file.
+ *
+ * Internal for focused filesystem migration tests; all production artwork path construction goes
+ * through WidgetStore's artFile and lesserArtFile helpers.
+ */
+internal fun resolveArtworkFile(artworkDirectory: File, id: String, px: Int, isCover: Boolean): File {
+    val current = currentArtworkFile(artworkDirectory, id, px, isCover)
+    val legacy = legacyArtworkFile(artworkDirectory, id, px, isCover)
+    return when {
+        current.exists() -> current
+        !legacy.exists() -> current
+        legacy.renameTo(current) -> current
+        else -> legacy
+    }
+}
+
+private fun currentArtworkFile(artworkDirectory: File, id: String, px: Int, isCover: Boolean): File =
+    File(artworkDirectory, artworkFilename(sha256FilenamePrefix(id), px, isCover))
+
+private fun legacyArtworkFile(artworkDirectory: File, id: String, px: Int, isCover: Boolean): File =
+    File(artworkDirectory, artworkFilename(legacySha1FilenamePrefix(id), px, isCover))
+
+private fun artworkFilename(prefix: String, px: Int, isCover: Boolean): String =
+    "${prefix}_${px}${if (isCover) "c" else ""}.png"
+
+private fun sha256FilenamePrefix(id: String): String =
+    MessageDigest.getInstance("SHA-256").digest(id.toByteArray()).joinToString("") { "%02x".format(it) }.take(16)
+
+private fun legacySha1FilenamePrefix(id: String): String =
+    MessageDigest.getInstance("SHA-1").digest(id.toByteArray()).joinToString("") { "%02x".format(it) }.take(16)
+
 internal fun shouldFetchArt(same: Boolean, missing: Boolean, songId: String, lastAttempt: String?): Boolean =
     missing && (!same || lastAttempt != songId)
 
````
