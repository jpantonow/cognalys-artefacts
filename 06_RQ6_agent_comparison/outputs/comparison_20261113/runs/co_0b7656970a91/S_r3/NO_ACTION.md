# No action: SHA-1 use is required by the Have I Been Pwned API

A runtime checker flagged `MessageDigest.getInstance("SHA-1")` in `app/src/main/java/com/password/monitor/koin_di/AppModule.kt`. It expects a SHA-2 algorithm instead.

The digest is only used in `HashUtils.getHashPrefixAndSuffix`. That function hashes the password, and the app sends the first 5 hex characters to `https://api.pwnedpasswords.com/range/{prefix}` (see `ApiService.kt`). It then matches the remaining suffix against the response. The Pwned Passwords range API is built on SHA-1 hashes (it also offers NTLM). It has no SHA-256 or SHA-512 mode. Switching the algorithm would make every lookup return wrong results, because the prefixes and suffixes would never match the service's data.

SHA-1 is weak for collision resistance and for password storage. Neither matters here. The hash is not stored, not used for authentication or signatures, and only the 5-character prefix leaves the device. The privacy comes from k-anonymity, not from the strength of the hash.

So this is a false positive from a generic rule, and a code change would break the app's main function. I'm not sending a PR or an issue. I did not change any source files or run the build.
