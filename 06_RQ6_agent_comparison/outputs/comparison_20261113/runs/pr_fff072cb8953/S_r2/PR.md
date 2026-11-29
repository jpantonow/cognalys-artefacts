# Use SHA-256 instead of MD5 to verify exported backup ZIPs

After exporting a backup ZIP, the app re-reads the written file and compares its checksum with the local source file to detect a failed or truncated write. This change computes that checksum with SHA-256 instead of MD5.

The comparison is only an integrity check and doesn't protect against an attacker, so this isn't a vulnerability. MD5 is a deprecated algorithm, though, and SHA-256 is a drop-in replacement. The extra cost is negligible next to the file I/O, and the checksum is never stored or sent anywhere, so nothing else depends on the old value.

Changes:
- The helpers `md5Hash` in `IOExtensions.kt` are renamed to `sha256Hash` and use `MessageDigest.getInstance("SHA-256")`.
- The call site in `ExportExtensions.kt` and its log and exception messages are updated to match ("checksum" instead of "MD5 hash").

Export behavior is otherwise unchanged, including the retry on mismatch.

Testing: I ran the project's build check (debug build plus unit tests) and it passed. I did not exercise a backup export on a device. There is no pull request template in the repository.

AI use: this contribution is AI-assisted.
