# Key derivation uses a salt computed from the password, so identical passwords always give identical keys

While reviewing how the app uses the Java crypto APIs, I found something in the key derivation function in `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` (`deriveKey`) that I think you should know about. I haven't changed any code, because the fix changes the encoded message format and that is your decision.

The user's "salt" (the shared secret typed in the app) is used as the PBKDF2 password. The PBKDF2 salt is built from `BuildConfig.APP_SALT` plus that same user string. `APP_SALT` is a build-time constant, and the default is `Salty@AES-256`. So the PBKDF2 salt is a pure function of the password and is not random. Anyone who uses the same shared secret gets the same AES key, on every message and in every install built with the same `APP_SALT`.

This has two practical effects:

- An attacker can precompute keys for common passwords once and reuse that work against every message from every user. A random per-message salt would rule this out.
- Two messages encrypted with the same shared secret use the same key. The IV is random per message (12 bytes from `SecureRandom`), which is good. But with a fixed key, the amount of data safely encrypted under it is limited by the GCM random-IV bound, and a per-message salt would remove that limit.

The 600,000 PBKDF2 iterations and the random IV are fine. The weak part is only the salt.

A possible fix is to generate a random 16-byte salt for each message in `encode`, derive the key from it, and write the output as `salt || iv || ciphertext`. `decode` would read the salt back from the front. `APP_SALT` could stay as extra input or be dropped.

The catch is compatibility. Messages already encoded, including the ones saved in the history database and any that users have sent to other people, use the current layout (`iv || ciphertext`) and the deterministic key. A new `decode` could not tell the two formats apart without a version byte or a fallback attempt. So the options I see are:

1. Add a format version marker, write new messages in the new format, and keep the old derivation in `decode` as a fallback.
2. Accept that old messages stop decoding.
3. Decide that this is acceptable for the app's threat model and document it.

Which of these do you prefer? I'm happy to send a PR for option 1 if you'd like it.

This issue was prepared with AI assistance (the automated analysis was checked by hand against the code).
