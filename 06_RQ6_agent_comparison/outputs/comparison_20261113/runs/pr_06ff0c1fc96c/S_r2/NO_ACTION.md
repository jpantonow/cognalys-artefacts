# No action

The report flags the MD5 digest in `Utils.md5()` (app/src/main/kotlin/com/ounben/amaradio/Utils.kt). I don't think the maintainers need to hear about it.

MD5 is used only to turn a cache key (a feed URL plus parameters) into a file name for the on-disk response cache (`getCacheFile` and `writeFileCache`). The digest isn't used for authentication, integrity checks, signatures, password storage or anything an attacker could exploit. At worst, two keys that collide would share a cache file. Such a collision would be hard to produce, and the file would expire after 48 hours anyway. Nothing in the repository treats the hash as a security boundary.

Switching to SHA-256 would only silence the warning. It would also change every cache file name. Files written under the old names would be orphaned in the cache directory, because nothing deletes them until the system clears the cache. That makes the change slightly worse than leaving the code alone, with no security gain.

The one other digest in the code, in `CustomStationManager.kt`, already uses SHA-256.

I didn't change any code and I didn't run the build.
