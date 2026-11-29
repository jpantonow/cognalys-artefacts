# Use SHA-256 to verify exported backup ZIPs

After exporting a backup, `exportAsZip` reads the temporary ZIP and the file written to the target URI back and compares their digests. The digest is computed with `MessageDigest.getInstance("MD5")` in `InputStream.sha256Hash` (formerly `md5Hash`). RVSec reported that call, and MD5 is a broken hash that current guidance recommends replacing.

I checked what the digest is used for. Both values are computed in the same process, compared right away and then dropped. They are never stored, sent anywhere or compared with an outside value. I don't claim a security problem here, since there is no secret and nobody is being authenticated. I'm making the change because RVSec reports the call and SHA-256 costs nothing extra.

The change uses `"SHA-256"` and renames the three `md5Hash` functions, their one caller and the related local variables and messages in `ExportExtensions.kt`. There are no other callers. Backups are unaffected, and no format or stored data changes.

I ran the project build and it passed. I didn't try it on a device, and I didn't check whether RVSec accepts the change. I added no test because this is a plain algorithm swap.
