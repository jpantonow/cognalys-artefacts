# Keep SHA-1 for Pwned Passwords lookups

No maintainer action is needed. The SHA-1 digest is used to query Have I Been Pwned's Pwned Passwords range API. The app sends only the first five hexadecimal hash characters over HTTPS and compares the remaining suffix against the returned hashes locally.

This matches the [documented API protocol](https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange). Replacing SHA-1 with SHA-256, SHA-384, or SHA-512 would prevent matches against the service's SHA-1 hashes and could incorrectly report compromised passwords as absent. This use does not depend on SHA-1 for collision-resistant signatures or secure password storage.

Source files are unchanged. No build was run because no code change is proposed.
