Reason: an external contract prevents the correction

The app creates a SHA-1 `MessageDigest` in `app/src/main/java/com/password/monitor/koin_di/AppModule.kt` and uses the result to query and compare password hashes in `app/src/main/java/com/password/monitor/utils/HashUtils.kt` and `app/src/main/java/com/password/monitor/api/ApiService.kt`. The reported algorithm value violates RVSec's check, but a security impact in this use has not been established.

[Have I Been Pwned's range API documentation](https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange) specifies SHA-1 or NTLM hashes, with SHA-1 as the default. Switching this client to SHA-256 would change the lookup and comparison without a corresponding supported SHA-256 format from the service.
