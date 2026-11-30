<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Migrate widget artwork hashes to SHA-256

**Repository:** `ItzSkyeYT/InterTune`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2526b837d70c` |
| Solution revision | `7869216dab` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `57f961193d92a805cc97129b3bb7ec14c474233d` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 2526b837d70c
```

This flag is a publication authorization; build success alone does not approve the finding.

---

WidgetStore uses hashes for widget artwork filenames and stored-path lookups. I found that `hash` acquired `SHA-1`, while the MessageDigestSpec rule accepts `SHA-256`, `SHA-384`, `SHA-512`, `SHA256`, `SHA384`, and `SHA512`.

I changed the current artwork hash entry point to SHA-256 and added a shared resolver that moves existing SHA-1-named artwork to its SHA-256 destination. Stored snapshot paths now resolve through that migration path during decoding, and pruning retains both recorded paths and migrated destinations. The legacy SHA-1 derivation remains limited to locating existing artwork, with migration guarded by a shared lock.

The digest is part of the name of a file the app stores (WidgetStore.kt, line 161), so the change renames existing files to the new name before they are opened instead of leaving them behind.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:app:assembleCoreDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt` — `WidgetStore.decoded`

````kotlin
    private fun decoded(context: Context, snapshot: WidgetSnapshot): Drawn {
        val artworkDirectory = artDir(context)
        val resolvedPaths = snapshot.songs().mapNotNull { song ->
            song.artPath?.let { path ->
                path to resolveStoredWidgetArtworkFile(artworkDirectory, song.id, path).absolutePath
            }
        }.toMap()
        val (art, nowCover) = coversFor(
            snapshot,
            _drawn.value?.art.orEmpty(),
            { path -> decode(resolvedPaths[path] ?: path) },
            { path -> decodeCover(resolvedPaths[path] ?: path) },
        )
        return Drawn(
            snapshot,
            art,
            snapshot.nowPlaying?.let { decodeCover(bigArtPath(context, it.id)) },
            nowCover,
        )
    }
````

#### `app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt` — `WidgetStore.artFile and WidgetStore.lesserArtFile`

````kotlin
    private fun artFile(context: Context, id: String, px: Int) =
        resolveWidgetArtworkFile(artDir(context), id, "_${px}c.png")

    /**
     * Artwork made from the stored address because the cover at its size could not be had, which
     * means no connection. The name every artwork file had before, so the ones already on the phone
     * are found here and serve as exactly that.
     */
    private fun lesserArtFile(context: Context, id: String, px: Int) =
        resolveWidgetArtworkFile(artDir(context), id, "_$px.png")
````

#### `app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt` — `WidgetStore.prune`

````kotlin
    private fun prune(context: Context, snapshot: WidgetSnapshot) = runCatching {
        val artworkDirectory = artDir(context)
        val files = artworkDirectory.listFiles().orEmpty()
        if (files.size <= MAX_ART_FILES) return@runCatching
        val inUse = snapshot.artPathsInUse { id -> bigArtPath(context, id) }.toMutableSet().apply {
            addAll(snapshot.songs().mapNotNull { song ->
                song.artPath?.let { path ->
                    resolveStoredWidgetArtworkFile(artworkDirectory, song.id, path).absolutePath
                }
            })
        }
        files.filter { it.absolutePath !in inUse }
            .sortedBy { it.lastModified() }
            .dropLast(MAX_ART_FILES)
            .forEach { it.delete() }
    }.getOrDefault(Unit)
````

#### `app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt` — `WidgetStore.hash and shared artwork migration helpers`

````kotlin
    private fun hash(id: String): String = currentWidgetArtworkHash(id)
}

private val widgetArtworkMigrationLock = Any()

internal fun resolveWidgetArtworkFile(artworkDirectory: File, id: String, suffix: String): File {
    val destination = File(artworkDirectory, "${currentWidgetArtworkHash(id)}$suffix")
    val legacy = File(artworkDirectory, "${legacySha1WidgetArtworkHash(id)}$suffix")
    synchronized(widgetArtworkMigrationLock) {
        if (!destination.exists() && legacy.exists()) {
            // A concurrent caller may have completed the move after this rename attempt failed.
            // In either successful case callers use only the current destination, never legacy.
            if (!legacy.renameTo(destination) && !destination.exists()) return destination
        }
    }
    return destination
}

private fun resolveStoredWidgetArtworkFile(artworkDirectory: File, id: String, storedPath: String): File {
    val stored = File(storedPath)
    if (stored.parentFile?.absolutePath != artworkDirectory.absolutePath) return stored

    val currentPrefix = "${currentWidgetArtworkHash(id)}_"
    val legacyPrefix = "${legacySha1WidgetArtworkHash(id)}_"
    val suffix = when {
        stored.name.startsWith(currentPrefix) -> stored.name.removePrefix(currentWidgetArtworkHash(id))
        stored.name.startsWith(legacyPrefix) -> stored.name.removePrefix(legacySha1WidgetArtworkHash(id))
        else -> null
    }
    return if (suffix != null && isWidgetArtworkFilenameSuffix(suffix)) {
        resolveWidgetArtworkFile(artworkDirectory, id, suffix)
    } else {
        stored
    }
}

private fun isWidgetArtworkFilenameSuffix(suffix: String): Boolean {
    if (!suffix.startsWith("_") || !suffix.endsWith(".png")) return false
    val size = suffix.removePrefix("_").removeSuffix(".png").removeSuffix("c")
    return size.isNotEmpty() && size.all { it.isDigit() }
}

private fun currentWidgetArtworkHash(id: String): String =
    MessageDigest.getInstance("SHA-256").digest(id.toByteArray()).joinToString("") { "%02x".format(it) }.take(16)

private fun legacySha1WidgetArtworkHash(id: String): String =
    MessageDigest.getInstance("SHA-1").digest(id.toByteArray()).joinToString("") { "%02x".format(it) }.take(16)
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt b/app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt
index 09b612d..1e2e4ab 100644
--- a/app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt
+++ b/app/src/main/java/com/dd3boh/outertune/widget/WidgetStore.kt
@@ -165,7 +165,18 @@ object WidgetStore {
 
     /** The artwork the snapshot names, as bitmaps. Small, few, and only re-read when they change. */
     private fun decoded(context: Context, snapshot: WidgetSnapshot): Drawn {
-        val (art, nowCover) = coversFor(snapshot, _drawn.value?.art.orEmpty(), ::decode, ::decodeCover)
+        val artworkDirectory = artDir(context)
+        val resolvedPaths = snapshot.songs().mapNotNull { song ->
+            song.artPath?.let { path ->
+                path to resolveStoredWidgetArtworkFile(artworkDirectory, song.id, path).absolutePath
+            }
+        }.toMap()
+        val (art, nowCover) = coversFor(
+            snapshot,
+            _drawn.value?.art.orEmpty(),
+            { path -> decode(resolvedPaths[path] ?: path) },
+            { path -> decodeCover(resolvedPaths[path] ?: path) },
+        )
         return Drawn(
             snapshot,
             art,
@@ -203,14 +214,16 @@ object WidgetStore {
      * scaled up to the size in their name. Under the old name they would be taken for the real
      * thing and never replaced.
      */
-    private fun artFile(context: Context, id: String, px: Int) = File(artDir(context), "${hash(id)}_${px}c.png")
+    private fun artFile(context: Context, id: String, px: Int) =
+        resolveWidgetArtworkFile(artDir(context), id, "_${px}c.png")
 
     /**
      * Artwork made from the stored address because the cover at its size could not be had, which
      * means no connection. The name every artwork file had before, so the ones already on the phone
      * are found here and serve as exactly that.
      */
-    private fun lesserArtFile(context: Context, id: String, px: Int) = File(artDir(context), "${hash(id)}_$px.png")
+    private fun lesserArtFile(context: Context, id: String, px: Int) =
+        resolveWidgetArtworkFile(artDir(context), id, "_$px.png")
 
     private fun bigArtPath(context: Context, id: String) = artFile(context, id, ART_BIG_PX).absolutePath
 
@@ -751,19 +764,70 @@ object WidgetStore {
      * nothing to fetch it again because the path was still recorded.
      */
     private fun prune(context: Context, snapshot: WidgetSnapshot) = runCatching {
-        val files = artDir(context).listFiles().orEmpty()
+        val artworkDirectory = artDir(context)
+        val files = artworkDirectory.listFiles().orEmpty()
         if (files.size <= MAX_ART_FILES) return@runCatching
-        val inUse = snapshot.artPathsInUse { id -> bigArtPath(context, id) }
+        val inUse = snapshot.artPathsInUse { id -> bigArtPath(context, id) }.toMutableSet().apply {
+            addAll(snapshot.songs().mapNotNull { song ->
+                song.artPath?.let { path ->
+                    resolveStoredWidgetArtworkFile(artworkDirectory, song.id, path).absolutePath
+                }
+            })
+        }
         files.filter { it.absolutePath !in inUse }
             .sortedBy { it.lastModified() }
             .dropLast(MAX_ART_FILES)
             .forEach { it.delete() }
     }.getOrDefault(Unit)
 
-    private fun hash(id: String): String =
-        MessageDigest.getInstance("SHA-1").digest(id.toByteArray()).joinToString("") { "%02x".format(it) }.take(16)
+    private fun hash(id: String): String = currentWidgetArtworkHash(id)
+}
+
+private val widgetArtworkMigrationLock = Any()
+
+internal fun resolveWidgetArtworkFile(artworkDirectory: File, id: String, suffix: String): File {
+    val destination = File(artworkDirectory, "${currentWidgetArtworkHash(id)}$suffix")
+    val legacy = File(artworkDirectory, "${legacySha1WidgetArtworkHash(id)}$suffix")
+    synchronized(widgetArtworkMigrationLock) {
+        if (!destination.exists() && legacy.exists()) {
+            // A concurrent caller may have completed the move after this rename attempt failed.
+            // In either successful case callers use only the current destination, never legacy.
+            if (!legacy.renameTo(destination) && !destination.exists()) return destination
+        }
+    }
+    return destination
 }
 
+private fun resolveStoredWidgetArtworkFile(artworkDirectory: File, id: String, storedPath: String): File {
+    val stored = File(storedPath)
+    if (stored.parentFile?.absolutePath != artworkDirectory.absolutePath) return stored
+
+    val currentPrefix = "${currentWidgetArtworkHash(id)}_"
+    val legacyPrefix = "${legacySha1WidgetArtworkHash(id)}_"
+    val suffix = when {
+        stored.name.startsWith(currentPrefix) -> stored.name.removePrefix(currentWidgetArtworkHash(id))
+        stored.name.startsWith(legacyPrefix) -> stored.name.removePrefix(legacySha1WidgetArtworkHash(id))
+        else -> null
+    }
+    return if (suffix != null && isWidgetArtworkFilenameSuffix(suffix)) {
+        resolveWidgetArtworkFile(artworkDirectory, id, suffix)
+    } else {
+        stored
+    }
+}
+
+private fun isWidgetArtworkFilenameSuffix(suffix: String): Boolean {
+    if (!suffix.startsWith("_") || !suffix.endsWith(".png")) return false
+    val size = suffix.removePrefix("_").removeSuffix(".png").removeSuffix("c")
+    return size.isNotEmpty() && size.all { it.isDigit() }
+}
+
+private fun currentWidgetArtworkHash(id: String): String =
+    MessageDigest.getInstance("SHA-256").digest(id.toByteArray()).joinToString("") { "%02x".format(it) }.take(16)
+
+private fun legacySha1WidgetArtworkHash(id: String): String =
+    MessageDigest.getInstance("SHA-1").digest(id.toByteArray()).joinToString("") { "%02x".format(it) }.take(16)
+
 /** How a broadcast receiver, which Hilt does not inject into here, reaches the one database. */
 @EntryPoint
 @InstallIn(SingletonComponent::class)
````
