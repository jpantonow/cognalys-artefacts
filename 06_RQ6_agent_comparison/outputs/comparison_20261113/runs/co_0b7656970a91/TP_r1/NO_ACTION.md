Reason: an external contract prevents the correction: impact not confirmed

The app obtains a SHA-1 `MessageDigest` in `app/src/main/java/com/password/monitor/koin_di/AppModule.kt` and uses it to split a password hash into a prefix and suffix in `app/src/main/java/com/password/monitor/utils/HashUtils.kt`. The prefix is sent to the Pwned Passwords range endpoint, and the suffix is compared with its response.

[Have I Been Pwned's API documentation](https://haveibeenpwned.com/API/v3#PwnedPasswords) specifies SHA-1 for the default range search. Changing only the app to SHA-256 would make the lookup incompatible with the returned hashes. The evidence does not establish a security impact from this use of SHA-1.
