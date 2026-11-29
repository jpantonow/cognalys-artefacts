# Store a random PBKDF2 salt with each encoded message

`HashUtils.encode` derives its AES key with `PBEKeySpec` and `SecretKeyFactory`. The PBKDF2 salt is `BuildConfig.APP_SALT` plus the user's salt text, and the same user text is also the password, so the salt is the same for every message. RVSec reported that this salt does not come from a randomized source. It also reported the `Cipher.init` call in `encode`, which receives the key built from it.

`encode` now fills 16 bytes from `SecureRandom` and passes them directly to `PBEKeySpec` as the salt. The output layout is `salt || iv || ciphertext`. To keep `APP_SALT` mattering, I pass it to the cipher as GCM additional data. A message encoded by a build with a different `APP_SALT` still fails to decode, as before.

`decode` tries the new layout first. If authentication fails, or the message is too short for that layout, it falls back to the old layout and the old fixed-salt derivation, so history and messages from earlier versions still decode. That fallback keeps a `PBEKeySpec` call with the fixed salt, and RVSec will still report it whenever an old message is decoded.

Messages encoded after this change cannot be decoded by earlier versions of the app. Decoding an old message, or a wrong key, now runs the key derivation twice, so it takes a bit longer.

The project builds (`build_check` passed). I haven't run it on a device, and the module has no unit-test source set, so I added no tests. Please check that RVSec accepts the change. `PBEKeySpec.clearPassword()` is still not called, and I left that alone.

AI assistance was used for this contribution.
