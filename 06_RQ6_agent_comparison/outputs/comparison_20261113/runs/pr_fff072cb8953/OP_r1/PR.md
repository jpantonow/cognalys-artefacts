# Use SHA-256 to check exported backup copies

During ZIP export, `exportAsZip` uses Java’s `MessageDigest` to compare the temporary archive with bytes read back from the destination URI. RVSec reported MD5 at that call under its algorithm rule. I switched both calculations to SHA-256, following [Android’s recommendation](https://developer.android.com/privacy-and-security/cryptography#choose-a-recommended-algorithm), and renamed the `md5Hash` overloads in `IOExtensions.kt` to `sha256Hash`, updating callers and diagnostics.

I’m addressing that report for a copy-error check, which does not authenticate backups. Both hashes are recomputed during each export and never stored, so the ZIP format stays unchanged. Users see SHA-256 in export verification errors.

The prescribed build check, all 209 debug unit tests, and ktfmt passed using temporary sandbox workarounds. I added no tests for this algorithm substitution. Device backup/restore behavior and RVSec acceptance remain unverified.
