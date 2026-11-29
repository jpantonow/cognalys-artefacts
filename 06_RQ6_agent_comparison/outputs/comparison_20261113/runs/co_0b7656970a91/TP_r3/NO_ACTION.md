Reason: an external contract prevents the correction: impact not confirmed

The app creates a SHA-1 `MessageDigest` in `app/src/main/java/com/password/monitor/koin_di/AppModule.kt:32` and uses it to split password hashes for breach lookups in `app/src/main/java/com/password/monitor/utils/HashUtils.kt:32-50`. The prefix is sent to Pwned Passwords and the returned suffix is compared locally.

The [Pwned Passwords API documentation](https://haveibeenpwned.com/API/v3#PwnedPasswords) specifies SHA-1 for this default range lookup and its response. Changing the app alone to SHA-256 would break that comparison. The reported SHA-1 use is established, but a security impact from this use has not been established.
