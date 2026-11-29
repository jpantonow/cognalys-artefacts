# Use a random salt for the PBKDF2 key in HashUtils

RVSec reported that the salt given to `PBEKeySpec` in `HashUtils` never came from a randomized source. Today the salt is the build's `APP_SALT` plus the passphrase, so the same passphrase always yields the same AES key. The `Cipher.init` report is about the key that spec produced, and the same change addresses it.

`encode` now draws a 16-byte salt from `SecureRandom`, derives the key from it, and writes `salt + IV + ciphertext`. `APP_SALT` is still used: it is passed to the cipher as GCM associated data. `decode` tries the new layout first and falls back to the old one, so messages and history entries from earlier versions still decrypt. That fallback still builds the old fixed salt, so RVSec will report that call whenever an old message is decoded.

Messages encoded with this version can't be read by older versions of the app.

I built the debug APK and the build passed. I haven't run the app or any tests, and the project has no unit-test source set. Whether RVSec accepts the change is unverified.

Maintainer choice: I kept `APP_SALT` as associated data. The alternative is dropping it from new messages.
