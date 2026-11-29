# No action

SHA-1 is used to query the Pwned Passwords range API, which expects the first five characters of a SHA-1 password hash and returns matching suffixes for comparison. It is not used here to store passwords or verify signatures. Changing the digest to SHA-256 would make the lookups incompatible with the service.

The existing use follows the [Pwned Passwords API protocol](https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange), so there is no change to propose for this finding.
