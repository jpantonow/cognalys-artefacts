# Use SHA-256 to verify exported backup ZIPs

After a backup ZIP is written to the chosen location, `exportAsZip` reads it back and compares its hash with the hash of the local temporary ZIP, to detect a corrupted or incomplete write. That hash was computed with `MessageDigest.getInstance("MD5")` in `IOExtensions.kt`. RVSec flagged this call, since MD5 is a broken hash and the other accepted choices are SHA-256, SHA-384 and SHA-512.

This change makes the three hash helpers use `MessageDigest.getInstance("SHA-256")`. Because the old names said MD5, I renamed them to `sha256Hash` and updated the one caller in `ExportExtensions.kt`, along with its local variable names and log/exception messages.

Both hashes are computed in the same export call and compared immediately. Nothing is stored or sent, so existing backups and data are unaffected. Users will only notice that the post-export check hashes the file with SHA-256, which is a bit slower on very large backups.

The project builds with this change (the build step also ran the unit tests, which passed). I haven't tried an export on a device, including to a SAF location.

AI assistance was used for this contribution.
