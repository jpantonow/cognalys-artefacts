# No action

The app uses SHA-1 to query the Have I Been Pwned Pwned Passwords range API: it sends the first five hash characters and compares the returned suffixes locally. The service specifies SHA-1 for this lookup, so changing the digest would make breach checks incompatible and could produce false negatives. This use is for a lookup protocol, not password storage.

See the [Pwned Passwords API documentation](https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange).
