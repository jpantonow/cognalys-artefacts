# Use SHA-256 instead of MD5 for cache file names

The feed cache in `Utils.kt` names its files `cache_<hash of the cache key>`. The hash was MD5. This changes it to SHA-256.

MD5 is not a security problem here. The hash only turns a cache key (a URL plus parameters) into a safe file name, and nothing depends on it resisting collisions. I'm proposing the change anyway because MD5 is deprecated, security scanners flag it, and SHA-256 is just as easy to use. The helper is renamed from `md5()` to `sha256()` to match.

One side effect: cache files are now named differently, so existing cached feeds won't be found after the update. They are refetched on the next request. The old files stay in the cache directory until Android clears it. Cached entries expire after 48 hours anyway, so the impact is small. File names grow from 32 to 64 hex characters plus the `cache_` prefix, well within filename limits.

I ran the debug build (`:app:assembleFossDebug`) and it passed. I did not run the app or exercise the cache by hand.

AI use: this contribution is AI-assisted.
