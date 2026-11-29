# Use SHA-256 to verify exported backup ZIPs

After exporting a backup, `exportAsZip` in `ExportExtensions.kt` hashes the temporary ZIP and the file just written to the chosen location, then compares the two to check the copy is intact. The hashing helpers in `IOExtensions.kt` call `MessageDigest.getInstance("MD5")`. RVSec reported that call, and it expects SHA-256, SHA-384 or SHA-512 there.

I changed the helper to use `MessageDigest.getInstance("SHA-256")`. I also renamed the three helpers from `md5Hash` to `sha256Hash`, renamed their two local variables and updated the log and exception messages, so no name still says MD5. The only callers are in `exportAsZip`.

The digest is computed in the same process on both sides and compared right away. It isn't stored, exported or compared with any earlier value, so backups made by older versions are unaffected. I don't claim a security impact here. I made the change because RVSec flagged the call. If you would rather keep MD5 for a plain integrity check, feel free to close this.

The project builds, and the unit tests that run with the build passed. I did not run an export on a device.

AI-assisted.
