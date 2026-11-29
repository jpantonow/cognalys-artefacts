The app uses SHA-1 to look up passwords in the Have I Been Pwned Pwned Passwords service. It sends the first five hexadecimal characters of the hash and compares the returned suffixes locally.

The [service's range API](https://haveibeenpwned.com/api/v3#SearchingPwnedPasswordsByRange) uses SHA-1 hashes by default. Switching to SHA-256, SHA-384, or SHA-512 would make those lookups incompatible and could produce incorrect results. This use is for matching the service's dataset, not for storing passwords, so no change or report is warranted for this finding.
