Reason: an external contract prevents the correction: impact not confirmed

RVSec reported that `MessageDigest.getInstance("SHA-1")` (`app/src/main/java/com/password/monitor/koin_di/AppModule.kt:32`, the Koin `single` that compiles to the reported lambda) uses SHA-1 where it expects SHA-256, SHA-384 or SHA-512. The source confirms it: the algorithm argument is the literal `"SHA-1"`, and the only consumer is `HashUtils.getHashPrefixAndSuffix` (`utils/HashUtils.kt:32-43`).

That function hashes the password the user typed. It upper-cases the hex digest and splits it into a 5-character prefix and the rest. Only the prefix goes out, in `ApiService.getHashes` (`api/ApiService.kt:27`, `https://api.pwnedpasswords.com/range/$prefix`). `getHashCount` (`HashUtils.kt:45-51`) then matches the remaining characters against the response on the device. `ScanFragment.kt:197,255` and `MultiPwdActivity.kt` are the callers. I found no other use of the digest, so it is not a stored value, a signature, a MAC or a password verifier.

The Have I Been Pwned range API fixes the algorithm. Its documentation (https://haveibeenpwned.com/API/v3#PwnedPasswords) says the endpoint "allows the first 5 characters of either a SHA-1 or an NTLM hash (not case-sensitive) to be passed to the API", and that SHA-1 is the default. SHA-256 is not offered. If the app hashed with SHA-256, the prefix would never match the service's SHA-1 list and every lookup would return a wrong result. NTLM is weaker than SHA-1 and is not a `MessageDigest` algorithm. So no change that the rule accepts keeps the feature working, and the violation stands as an external contract.

I found no security impact. The hash is a lookup key in a k-anonymity query, not an integrity or authentication check, and the full hash never leaves the device. I searched the repository for other `MessageDigest`, SHA and hash uses and found none. Nothing is suppressed, and the README and PRIVACY.md say nothing more about this choice.

I made no source edits.
