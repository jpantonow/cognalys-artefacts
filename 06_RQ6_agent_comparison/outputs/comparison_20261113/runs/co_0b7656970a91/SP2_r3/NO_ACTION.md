Reason: an external contract prevents the correction: impact not confirmed

RVSec reported `MessageDigest.getInstance("SHA-1")` in the Koin module (`app/src/main/java/com/password/monitor/koin_di/AppModule.kt:32`). The call is real, and SHA-1 is not among the algorithms RVSec expects (SHA-256, SHA-384, SHA-512), so the report is accurate about the value.

That digest is only used in `HashUtils.getHashPrefixAndSuffix` (`app/src/main/java/com/password/monitor/utils/HashUtils.kt:32-41`). It hashes the password the user typed, or each password in the multi-password list. The hex digest is split into a 5-character prefix and a suffix. `ApiService.getHashes` (`app/src/main/java/com/password/monitor/api/ApiService.kt:27`) sends only the prefix to `https://api.pwnedpasswords.com/range/<prefix>`. `getHashCount` then looks for the suffix in the response. The callers are `ScanFragment.kt:197,255` and `MultiPwdActivity.kt:125-126`.

The Have I Been Pwned API v3 documentation (https://haveibeenpwned.com/API/v3#PwnedPasswords) says the range endpoint takes "the first 5 characters of either a SHA-1 or an NTLM hash". It says Pwned Passwords defaults to SHA-1 and does not mention SHA-256. The service's published corpus is indexed by SHA-1 (or NTLM), so the app has to send a SHA-1 prefix and compare a SHA-1 suffix. Switching to SHA-256 would make every lookup report that nothing was found. NTLM, the only other accepted hash, is weaker than SHA-1 and needs a `mode=ntlm` request, so it would not help.

The hash is not used for storage, authentication or integrity, and nothing is persisted. So I found no security impact in this app. The external service fixes the value, and I did not make a change that would only hide the call from the checker.

What I checked: the whole of `AppModule.kt` and `HashUtils.kt`, every call to `getHashPrefixAndSuffix` and `MessageDigest` in `app/src/main`, and the API client. What I could not check is the service's behaviour, which comes only from its documentation. No build was run because no code was changed.
