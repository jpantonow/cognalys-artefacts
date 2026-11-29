# No action: password-hash salt warning in `WebAccessUsers.derive`

The runtime checker flagged the salt (second argument of `PBEKeySpec`) in `derive` in `WebAccessUsers.kt` as not coming from a randomized source. I read the code and think this is a false positive.

Every salt that is stored for an account is created by `random()`. It fills 24 bytes from `SecureRandom` and hex-encodes them, giving 192 bits of salt. This happens in all four places where a new hash is made: the legacy-account migration, the first-run admin account, `add`, and `resetPassword`. `derive` is called with that string, which is converted back to bytes with `toByteArray()`. Between creation and use the value goes through hex formatting, a `String`, and in many cases a round trip through `SharedPreferences` as JSON. The checker can only follow the raw `SecureRandom` bytes, so it loses track of them at that point.

The other call to `derive` is in `login`. It uses the salt saved for the user. If the username doesn't exist, it uses a fixed dummy salt so the response time doesn't show whether the account exists. That dummy hash is never stored or compared against a real credential. A real salt is still required for the comparison to succeed.

The parameters are also sound: PBKDF2-HMAC-SHA256 with 210,000 iterations and a 256-bit output, a constant-time hash comparison, and `clearPassword()` after use. I found no code path where a weak or predictable salt is stored, so there is nothing to change and nothing to report to the maintainers.
