# Use SHA-256 to check exported backup copies

`exportAsZip` currently uses Java `MessageDigest` with MD5 to compare the temporary backup ZIP with its exported copy. RVSec reported this MD5 call. I changed it to SHA-256, following [Android’s algorithm recommendation](https://developer.android.com/privacy-and-security/cryptography), and renamed the helpers, callers, variables, and diagnostics.

I made this change in response to RVSec; these hashes check the copy and do not authenticate backups. Both hashes are recomputed during the export and never saved, so the backup format is unchanged. Users will see SHA-256 in copy-check failure details.

The supplied check (`:app:testDebugUnitTest`) passed after I skipped local Git-hook installation and gave Robolectric a writable temporary home. I added no tests for this algorithm swap. I haven't checked device exports, older-backup restores, or RVSec acceptance.
