# Use SHA-256 instead of MD5 to verify exported backup ZIPs

After a backup ZIP is copied to the chosen destination, the export code re-reads both the source and the copy and compares a hash of each to confirm the copy is intact. That hash was MD5.

This change switches the comparison to SHA-256. The helper functions are renamed from `md5Hash` to `sha256Hash`, and the local variables, log message and exception message that mentioned MD5 are updated to match.

This is not a vulnerability fix. The hash is only used to detect a bad copy, not to authenticate anything, so MD5 was not exploitable here. I'm proposing it because MD5 is deprecated and flagged by static and runtime crypto checks, and SHA-256 costs almost nothing extra for this use. The verification logic and retry behaviour are unchanged. The hashes are never stored or sent anywhere, so there is no compatibility concern with existing backups.

I built the project and ran the debug unit tests with `build_check`. The build and tests passed. I did not run an on-device export.

AI use: this contribution is AI-assisted.
