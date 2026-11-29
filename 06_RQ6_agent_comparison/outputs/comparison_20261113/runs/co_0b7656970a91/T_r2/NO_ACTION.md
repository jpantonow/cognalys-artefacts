# No action

The app uses SHA-1 to look up compromised passwords through the Have I Been Pwned range API. It sends the first five hexadecimal characters of the hash and compares the remaining characters locally with the returned suffixes. The [API requires SHA-1 for this lookup](https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange); changing to SHA-256 would make the results incompatible and could cause compromised passwords to be missed.

This use is for matching the service's password corpus, not for storing passwords or verifying signatures. No change or maintainer report is warranted for this finding.
