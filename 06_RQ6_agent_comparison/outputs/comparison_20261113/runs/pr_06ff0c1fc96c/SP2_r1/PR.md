# Name API cache files with SHA-256 instead of MD5

In `Utils.kt`, the private string helper hashed the cache key (the request path plus its parameters) with `MessageDigest.getInstance("MD5")`. The hex digest named the response files that `getCacheFile` and `writeFileCache` keep in `cacheDir`. RVSec reported this call because it expects SHA-256, SHA-384 or SHA-512 and found MD5.

MD5 is a broken hash, so I switched the call to `MessageDigest.getInstance("SHA-256")` and renamed the helper from `md5` to `sha256`. It is private and has only those two callers. The cache key is not a secret and I don't see a security impact here. I'm sending this because RVSec flags the call and a drop-in replacement exists.

Cache files written by earlier versions have MD5-based names and will no longer be found. They are re-downloaded on the next request, and the old files aren't deleted by this change; they stay in the cache directory until Android or the user clears it. File names become 6 + 64 characters, well under the filename limit. Nothing else reads these files, and `cacheDir` is not backed up. Nothing was added to the unit tests, since this is a plain algorithm swap. The project builds (`build_check`, FossDebug); I haven't tried it on a device or re-run RVSec on the result.
