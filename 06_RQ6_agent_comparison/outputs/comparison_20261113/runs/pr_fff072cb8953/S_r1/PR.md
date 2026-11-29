# Use SHA-256 instead of MD5 to verify exported backup ZIPs

After a backup ZIP is written to the target location, `exportAsZip` re-reads both the local temporary file and the exported file and compares their hashes to detect a corrupted or truncated write. That comparison used MD5.

This change switches the comparison to SHA-256. The helpers are renamed from `md5Hash` to `sha256Hash`, and the log and exception messages now say SHA-256.

This is not a vulnerability fix. The hash is only used to compare two copies of the same file, so MD5 was functionally adequate there. I made the change because MD5 is a deprecated algorithm that static and runtime crypto checkers flag, and SHA-256 is a drop-in replacement that is available on every supported Android version. The hash value is never stored or persisted, so there are no compatibility concerns with existing backups. The cost is slightly more CPU time when verifying large backups.

There is no behaviour change otherwise: the retry-on-mismatch logic is untouched.

I ran the project's build check (compile plus debug unit tests) and it passed. I did not test an actual export on a device.

AI use: this contribution is AI-assisted.
