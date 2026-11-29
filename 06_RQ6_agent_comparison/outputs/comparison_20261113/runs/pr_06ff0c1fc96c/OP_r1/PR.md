# Use SHA-256 for API response cache filenames

`Utils.kt` currently uses Java's `MessageDigest` with MD5 to hash the relative API path and query parameters into response-cache filenames. RVSec reported this call under its digest-algorithm rule. I switched it to SHA-256 and renamed the private helper and both callers. I made this change to address RVSec's report; these hashes select cache entries and do not authenticate responses.

Users will need a connection to refill response caches after updating because existing MD5 filenames are no longer looked up. Earlier app versions also cannot find the new cache filenames. The 48-hour expiry stays unchanged.

I ran `/home/antonow/comparison_20261113/bin/build_check` successfully for `:app:assembleFossDebug` with `ANDROID_USER_HOME` set to a writable temporary directory. I did not run tests, test on a device or rerun RVSec.
