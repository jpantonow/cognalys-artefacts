# Use SHA-256 to verify the exported backup ZIP

After `exportAsZip` copies the backup ZIP to the target URI, it reads both files back through `MessageDigest.getInstance("MD5")` and compares the two digests. If they differ, it retries the export or throws. RVSec flagged that `MessageDigest` call because MD5 is a broken hash and is not one of the algorithms it expects (SHA-256, SHA-384, SHA-512).

I changed the algorithm to `SHA-256` in `InputStream.sha256Hash` in `IOExtensions.kt`. Nothing else changes in how the digest is computed. The digests are only computed and compared inside this one export call. They are not stored, exported or sent anywhere, so no existing backup or setting is affected. I don't see a security impact here. The change is made because RVSec reports the call, and the result is a stronger comparison.

Since the name `md5Hash` would now be wrong, I renamed the three overloads to `sha256Hash` and updated the one caller and its import in `ExportExtensions.kt`. I also updated the log and exception messages that said "MD5", and the two local variable names. No test was added, because this is a plain algorithm swap.

The project builds with this change. I did not run the export on a device. SHA-256 is slower than MD5, so very large backups may take slightly longer to verify. Reviewers may want to check this.

AI assistance was used for this contribution.
