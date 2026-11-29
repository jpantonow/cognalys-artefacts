Reason: an external contract prevents the correction: impact not confirmed

RVSec's report is accurate about the call. `app/src/main/java/com/password/monitor/koin_di/AppModule.kt:32` registers `MessageDigest.getInstance("SHA-1")`, and that is the java.security.MessageDigest the report names. I read the file and found no other digest call in the app. The only user is `HashUtils.getHashPrefixAndSuffix` (`utils/HashUtils.kt:32-43`). It hashes the password the user typed, upper-cases the hex, and splits it into the first 5 characters and the rest.

The prefix is sent to `https://api.pwnedpasswords.com/range/$prefix` (`api/ApiService.kt`). The suffix is compared locally against the response lines (`HashUtils.getHashCount`). This is the Have I Been Pwned "Pwned Passwords" range lookup, which the README names as the app's purpose.

That service fixes the algorithm. Its API documentation (https://haveibeenpwned.com/API/v3#PwnedPasswords) says the range endpoint takes "the first 5 characters of either a SHA-1 or an NTLM hash". It returns SHA-1 suffixes by default and NTLM with `?mode=ntlm`. It offers no SHA-256, SHA-384 or SHA-512 mode. If the client hashed with SHA-256, the prefix would not match any entry on the server and the app would report wrong results.

The hash is therefore a lookup key for a third party's fixed protocol. It is not an integrity or authentication control the app chose. The only other algorithm the service accepts, NTLM, is not in RVSec's list either, and it is not a MessageDigest algorithm on Android. I found no stored data that depends on the digest. The result is not persisted or compared against anything else in the repository.

I wrote no patch. Any change on the client alone would break the app's one function. The call is also not a security weakness here: only 5 hex characters of the hash leave the device.
