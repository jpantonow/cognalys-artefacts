# Key derivation uses a non-random salt (derived from the passphrase and a build-time constant)

`HashUtils.deriveKey` builds the PBKDF2 salt as `BuildConfig.APP_SALT + userSalt`. `userSalt` is also the PBKDF2 password. `APP_SALT` defaults to the public string `Salty@AES-256` unless the `APP_SALT` environment variable is set at build time. So the derived key depends only on the passphrase the user types. Nothing random goes into it.

This has a few consequences:

- Every message encrypted with the same passphrase uses the same AES key. Only the random 12-byte GCM IV differs. With AES-GCM, the more messages share a key, the more the random-IV collision limits matter.
- An attacker can precompute PBKDF2 results for common passphrases once and use them against anyone using the default build. The 600,000 iterations make this slower, but it is not the same as a per-message random salt.
- The README describes the passphrase as a shared "Salt (Key)". The word "salt" in the UI and code actually means the password. The real KDF salt is the thing that is missing.

I did not send a patch. The usual fix is to generate a random salt (for example 16 bytes from `SecureRandom`) in `encode`, derive the key from it, and store it with the output, e.g. `salt || iv || ciphertext`. That changes the encoded format. Messages produced by the current app version could no longer be decoded by a new version unless there is a fallback, and messages produced by a new version could not be decoded by older installs. Since people exchange these strings between devices, I think the maintainers should decide how to handle that.

Possible options:

1. Switch to the new format and add a fallback in `decode`. It would try the new layout first. If GCM authentication fails, it would retry with the old fixed-salt derivation. This keeps old messages and history readable. New messages would not be readable by old app versions.
2. Add an explicit version byte to the new format. This is cleaner, but the old format has no marker, so `decode` still needs the try-then-fall-back step for legacy input.
3. Keep the current format and document that the passphrase must be strong and that the key is deterministic per passphrase. This is the cheapest option but leaves the weakness above.

If the maintainers pick option 1 or 2, I can open a PR with it. If they want to keep the current behaviour, this issue can be closed.

In `encode`, the key passed to `Cipher.init` comes from that same derivation. Fixing the derivation covers it, so I don't think it needs separate work. The GCM IV in `encode` is already random per message.

This was found with an automated runtime checker on the built APK. I read the code to confirm it. This report was written with AI assistance. I did not change any code or run the build.
