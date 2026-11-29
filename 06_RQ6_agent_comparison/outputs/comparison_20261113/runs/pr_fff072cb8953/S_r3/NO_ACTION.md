# No action: MD5 use in backup export verification

A runtime checker flagged the `md5Hash` helper in `IOExtensions.kt` because it calls `MessageDigest.getInstance("MD5")`.

I looked at where the helper is used. Its only caller is `exportAsZip` in `ExportExtensions.kt`. After the backup ZIP is copied to the destination URI, it hashes the source file and the copied file and compares the two. The purpose is to catch an incomplete or corrupted copy, for example from a storage access framework write. If they differ, the export is retried once and then fails.

That is an integrity check against accidental corruption. Both files are produced by the app on the same device. No attacker model is involved, the digest is never stored or sent anywhere, and nothing is authenticated, signed or used as a password or key. The known weaknesses of MD5 (deliberate collisions) do not matter here.

Changing the algorithm would not fix a bug or improve user safety. It would add some churn and a little extra hashing time on large backups. The warning comes from a generic rule that does not know how the hash is used. I don't think it is worth sending the maintainers a pull request or an issue.

If the maintainers later want to silence such scanner reports, swapping the algorithm name to SHA-256 would be a one-line change. Nothing needs to be fixed.
