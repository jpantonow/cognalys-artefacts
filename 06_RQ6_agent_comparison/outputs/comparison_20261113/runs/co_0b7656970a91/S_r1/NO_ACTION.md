# No action needed: SHA-1 use in the password hasher

The checker flagged the `MessageDigest.getInstance("SHA-1")` call in `app/src/main/java/com/password/monitor/koin_di/AppModule.kt` because SHA-1 is not on its list of recommended digests.

This is intentional and should not be changed. The app checks passwords against the Have I Been Pwned "Pwned Passwords" range API (`https://api.pwnedpasswords.com/range/<prefix>`, see `ApiService.kt`). That service is keyed on SHA-1: the client sends the first 5 hex characters of the password's SHA-1 hash and compares the remaining 35 characters with the returned suffixes (`HashUtils.kt`). Its dataset only contains SHA-1 (and NTLM) hashes, so using SHA-256 or any other digest would make every lookup return no match and silently report all passwords as not breached.

The hash is not used for authentication, integrity, signatures or password storage. Only a 5-character prefix leaves the device, and collision resistance is irrelevant to the lookup. The weakness of SHA-1 that the check is warning about does not apply here.

Nothing is sent to the maintainers. A code change would break the feature, and an issue would only ask them to look at a deliberate design choice. I did not change any files other than this note, and I did not run the build because no source was modified.
