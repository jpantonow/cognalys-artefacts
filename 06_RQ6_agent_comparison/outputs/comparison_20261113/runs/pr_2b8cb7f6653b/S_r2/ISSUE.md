# Key derivation uses a fixed, non-random salt; consider a per-message random salt (format change)

While running a runtime checker for Java crypto API usage against a build of the app, it flagged the PBKDF2 key derivation in `app/src/main/java/com/vauth/salty/utils/HashUtils.kt` (`deriveKey`).

The salt passed to PBKDF2 is `BuildConfig.APP_SALT + userSalt`. `APP_SALT` is a build-time constant (default `Salty@AES-256`, in `app/build.gradle`). `userSalt` is the shared secret the user types in, and the same string is also used as the PBKDF2 password. So nothing in the salt is random. The same secret always gives the same AES key, on every message and every device.

This is not an obvious bug. The code needs to derive the same key when decoding, and the ciphertext does not carry a salt. The IV is already random per message, and the AES-GCM output looks fine. The practical effect is that anyone who captures messages can attack the shared secret offline, and precomputed work carries across all users who share the same `APP_SALT` (the default is public in the repository). A per-message random salt would remove that sharing and also make every message use a different key.

A possible fix is to generate a random 16-byte salt in `encode`, derive the key from it (plus the app salt if you want to keep it), and write the output as `salt || iv || ciphertext`. `decode` would read the salt from the front. Old messages could still be read by trying the new layout first and falling back to the current one if the GCM tag check fails.

I have not sent a patch because it changes the message format. Messages encoded by a new version could not be decoded by older versions of the app, and that affects anyone exchanging messages between devices. The history database also stores the old-format strings. Whether that trade-off is acceptable is your decision, so I would like to know before writing it. I can send a PR if you want this.

The checker also flagged the `Cipher.init` call in `encode`, saying its key came from the derivation above. That is the same finding showing up again further down the code. The IV and GCM parameters there are fine, and I would not change anything for it separately.

This report was prepared with AI assistance. I did not change any code or run the build.
