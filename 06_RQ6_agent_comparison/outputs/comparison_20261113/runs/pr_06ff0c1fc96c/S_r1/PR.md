# Use SHA-256 instead of MD5 for cache file names

The file cache in `Utils.kt` derives each cache file name from a hash of the cache key. It used MD5 for this. This change switches it to SHA-256 and renames the helper from `md5()` to `sha256()`.

MD5 isn't a security risk here, because the hash only names files in the app's private cache directory. But MD5 is deprecated and gets flagged by crypto-usage checkers. SHA-256 is already used elsewhere in the app (`CustomStationManager`), and the change is small, so this keeps the app on one digest.

Cache file names go from 32 to 64 hex characters, which is well within filesystem limits. Files already in the cache under their old MD5 names won't be found again. That only costs one re-fetch per entry, since cache entries expire after 48 hours anyway, and the cache directory is cleaned up by Android as needed.

I ran `:app:assembleFossDebug` and it built successfully. I didn't test the cache behaviour on a device.

This contribution is AI-assisted.
