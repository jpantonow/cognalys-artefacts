# Keep SHA-1 for Pwned Passwords lookups

No change or issue is warranted for this SHA-1 use. The app hashes the entered password locally, sends only the first five hexadecimal characters to the Pwned Passwords range endpoint over HTTPS, and compares the remaining suffix against the response locally. This matches the [documented API protocol](https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange).

The digest is a breach-database lookup value, not a stored authentication credential, signature, or integrity check. Replacing SHA-1 with SHA-256, SHA-384, or SHA-512 would produce incompatible prefixes and suffixes, causing breached passwords to appear absent. SHA-1's collision weaknesses do not justify changing this protocol-required use.
