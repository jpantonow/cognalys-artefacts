# No action: password-hash salt warning is a false positive

The runtime checker reported that the salt passed to `PBEKeySpec` in `WebAccessUsers.derive` was not observed to come from a randomized source.

I read `android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt` and found that the salt is random in every case where a hash is stored:

- `add`, `resetPassword` and the initial admin/legacy migration in `init` all get the salt from `random()`. That function fills 24 bytes from `SecureRandom` and hex-encodes them.
- `derive` then calls `salt.toByteArray()` on that hex string. The data is still random, but it has gone through a String conversion, which a runtime taint-style check can't follow. That is the most likely reason it wasn't observed.
- When an existing account logs in, the salt is read back from the stored value that `random()` produced.

The one constant salt is `"0".repeat(48)` in `login`. It is used only when the username doesn't exist, so that the failed attempt costs about as much time as a real one. The result is thrown away, and `user == null` already forces a 401. It is not used to protect any stored password.

The salt is 192 bits of entropy, the iteration count is 210,000, and the password is cleared after use. I found nothing to fix. Changing the salt encoding would invalidate every stored hash, or would need a migration, for no security gain.
