# Use SHA-256 to name the API cache files

I ran the app under RVSec, which reported the `MessageDigest.getInstance("MD5")` call in `Utils.kt`. That call hashes the cache key (the request path plus its query parameters) to build the `cache_<hex>` file name that `getCacheFile` and `writeFileCache` use in the app's cache directory.

I changed the call to `MessageDigest.getInstance("SHA-256")` and renamed the private helper from `md5` to `sha256`, so its name still matches what it does. MD5 is a broken hash. RVSec's message lists SHA-256 among the algorithms it expects. This is not a security fix: the hash only names cache files, and I did not find any security use of it.

Cache file names get longer, 64 hex characters instead of 32. Cache files written by earlier versions will no longer be found, so each request is fetched once more. Cached entries already expire after 48 hours, and old files are not deleted, so the system clears them when it needs space. Nothing else in the repository computes or reads these names.

The project builds (`build_check` passed). I did not run tests or try it on a device. I left the old CHANGELOG line about MD5-hashed caching as it was. If you would rather keep MD5 for a cache name, this can be closed.

AI assistance was used for this contribution.
