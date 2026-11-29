Reason: an external contract prevents the correction: impact not confirmed

The app computes a SHA-1 digest of the password and sends its first five hexadecimal characters to the Pwned Passwords range API, then compares the remaining characters with the returned suffixes (`app/src/main/java/com/password/monitor/utils/HashUtils.kt:32-50`, `app/src/main/java/com/password/monitor/api/ApiService.kt:24-27`). The reported `MessageDigest` algorithm therefore violates RVSec's rule, but a security impact from this use has not been established.

The [Pwned Passwords API documentation](https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange) specifies SHA-1 for the default range and response. Changing the client to SHA-2 alone would no longer perform the documented lookup. No source change is proposed.
