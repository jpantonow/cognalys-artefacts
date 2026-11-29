# Use SHA-256 to name API cache files

`Utils.getCacheFile` and `Utils.writeFileCache` name each cached API response `cache_<hash>`, where the hash is computed in the private `String.md5()` helper with `MessageDigest.getInstance("MD5")` over the request path plus its query parameters. RVSec reported that MD5 call; SHA-256 is among the algorithms it expects.

MD5 has known collision attacks, so I replaced it with `MessageDigest.getInstance("SHA-256")` and renamed the helper to `sha256()` so its name matches what it does. Nothing else changed: the key, the `cache_` prefix, the 48-hour expiry and the hex encoding are the same. I'm not claiming a security impact here. The hash only names files in `cacheDir`, so this is done because RVSec reports the call.

Cache files written by earlier versions are named with the MD5 value and will no longer be found, so the first requests after the update go to the network. They sit in the app's cache directory, which Android may clear when space is needed, and I found no other code that reads these file names. I ran the build and it passed. I did not run the tests or try it on a device. A maintainer may prefer to leave this as is, since the hash is not a security control.
