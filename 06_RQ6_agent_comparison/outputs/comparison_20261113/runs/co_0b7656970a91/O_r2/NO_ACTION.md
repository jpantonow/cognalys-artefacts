# Keep SHA-1 for Pwned Passwords lookups

No code change or issue is warranted for this finding. The digest in `AppModule.kt` is consumed by `HashUtils.getHashPrefixAndSuffix` for Pwned Passwords lookups. `ApiService.getHashes` sends only the first five hexadecimal characters over HTTPS to the range endpoint; the remaining suffix is compared locally against the response.

The [Pwned Passwords API documentation](https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange) specifies SHA-1 for this request. This digest is a lookup value, not a password-storage or authentication mechanism, and the lookup does not rely on collision resistance. Replacing it with SHA-256, SHA-384, or SHA-512 would query a different prefix and produce suffixes that cannot match the service's SHA-1 results, causing breached passwords to be reported as absent.
