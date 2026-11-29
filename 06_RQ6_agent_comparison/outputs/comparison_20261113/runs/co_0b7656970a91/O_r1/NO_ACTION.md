# No action needed for SHA-1 password lookups

SHA-1 is required for the app's current Pwned Passwords API requests. The app hashes the entered password locally, sends only the first five hexadecimal characters to the range endpoint over HTTPS, and compares the remaining characters with the returned hash suffixes. This matches the [documented API format](https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange).

The digest is used to look up known breached passwords, rather than to store authentication credentials or verify integrity. Replacing it with SHA-256, SHA-384, or SHA-512 would prevent matches against the service's SHA-1 data and could incorrectly report breached passwords as absent. No source change or issue is warranted for this finding.
