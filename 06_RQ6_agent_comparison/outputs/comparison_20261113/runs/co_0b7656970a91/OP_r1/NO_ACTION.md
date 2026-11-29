Reason: an external contract prevents the correction

Confirmed: RVSec reported SHA-1, and `app/src/main/java/com/password/monitor/koin_di/AppModule.kt:32` supplies that literal to Java's `MessageDigest.getInstance`. The reported algorithm restriction is therefore broken.

Confirmed: `HashUtils.getHashPrefixAndSuffix` hashes the password bytes and splits the uppercase hexadecimal result after five characters (`app/src/main/java/com/password/monitor/utils/HashUtils.kt:32`). The app sends the prefix to Pwned Passwords and compares the remaining characters locally (`app/src/main/java/com/password/monitor/api/ApiService.kt:27`; `app/src/main/java/com/password/monitor/utils/HashUtils.kt:45`). The [service documentation](https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange) specifies SHA-1 suffixes for this request without a mode parameter.

Inferred: replacing SHA-1 with SHA-256, SHA-384 or SHA-512 only in this client would prevent those suffix comparisons from matching, breaking breach checks. The external service fixes this value; this is not a false positive. Security impact from this algorithm choice is not established by the examined lookup and comparison code. [Android's guidance](https://developer.android.com/privacy-and-security/cryptography#choose-a-recommended-algorithm) recommends SHA-2 when third-party compatibility does not constrain the choice.

I left the source unchanged. No patch was drafted, and no build, tests or device checks were run.
