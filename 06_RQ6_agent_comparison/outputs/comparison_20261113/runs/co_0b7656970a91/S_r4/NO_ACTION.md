# No action: SHA-1 use is required by the Pwned Passwords API

The checker flagged the `MessageDigest.getInstance("SHA-1")` call in `app/src/main/java/com/password/monitor/koin_di/AppModule.kt`, because SHA-1 is not on its list of recommended hash algorithms.

This digest is not used for security. `HashUtils.getHashPrefixAndSuffix` hashes the password, sends only the first 5 hex characters to `https://api.pwnedpasswords.com/range/<prefix>` (`ApiService.kt`), and compares the rest of the hash locally against the returned list. The Pwned Passwords range API is keyed on SHA-1 hashes (or NTLM, which is weaker). The app's lookups only work with SHA-1.

Switching to SHA-256 or another algorithm would make the prefix and suffix match nothing in the service. Every password would then be reported as not breached, which is a wrong and dangerous result for this app. The hash does not protect or authenticate anything, so SHA-1's collision weakness does not apply. A code change would be harmful, and there is nothing useful to tell the maintainers.

If the maintainers want to silence the warning, they could add a short comment at the call site saying that SHA-1 is required by the API. I am not proposing that, because it would not change behaviour.
