# Hash API cache file names with SHA-256 instead of MD5

In `Utils.kt`, the private string helper hashes the cache key (the relative API URL plus its query parameters) with `MessageDigest.getInstance("MD5")`. The hex result names the file under `cacheDir` that `getCacheFile` and `writeFileCache` use for downloaded API responses. RVSec reported the MD5 call.

This changes the call to `MessageDigest.getInstance("SHA-256")` and renames the helper to `sha256()` so the name still matches. Its three references are all in `Utils.kt`. MD5 is no longer recommended as a general-purpose hash, and SHA-256 is available on every Android version (the app's minSdk is 26). I'm making the change because RVSec reports the MD5 call. I haven't found a security impact here, since the name only locates a cache file.

Cache files written under the old MD5 names are no longer found, so each API response is fetched once more and cached under its new name. Cache files from earlier versions stay in the cache directory until Android or the user clears it. Nothing else reads these names; I only searched this repository.

The project builds (`assembleFossDebug` passed). I didn't run the unit tests or test on a device. I added no test, because this is a plain algorithm swap.
