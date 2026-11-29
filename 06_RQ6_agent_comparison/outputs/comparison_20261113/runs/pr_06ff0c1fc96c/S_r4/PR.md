# Use SHA-256 instead of MD5 for cache file names

The file cache in `Utils.kt` names each cache file after a hash of its cache key (`cache_<hash>`). That hash was MD5. This change computes it with SHA-256 instead, in both `getCacheFile` and `writeFileCache`. The helper is renamed from `md5` to `sha256` to match.

MD5 is not being used here for anything security-sensitive, so this is not fixing a vulnerability. The reason to change is that MD5 is a broken hash, and there is no cost to avoiding it. Two different cache keys can no longer be made to share a file name, and the project no longer relies on a deprecated algorithm that security tooling flags.

Behaviour change: cache file names are now 64 hex characters instead of 32, which is well within file name limits. Existing `cache_*` files written under the old names will no longer be found, so the first load after updating is a cache miss and the data is fetched again. The cache is already discarded after 48 hours, so this is a one-time refetch. The old files are left in the cache directory, where Android can clear them like any other cache data. I did not add code to delete them.

I ran the build (`assembleFossDebug`) and it passed. I did not run the app or exercise the cache at runtime.

AI use: this contribution is AI-assisted.
