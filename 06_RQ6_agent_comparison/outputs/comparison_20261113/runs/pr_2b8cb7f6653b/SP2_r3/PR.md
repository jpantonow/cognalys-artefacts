# Use a random PBKDF2 salt for each message in HashUtils

RVSec, a runtime checker for Java crypto API use, reported that the salt given to `PBEKeySpec` in `HashUtils` was not observed to come from a random source. Today the key for AES-GCM is derived from the passphrase the user types, with a salt made of the build's `APP_SALT` plus that same passphrase. The salt is therefore identical for every message encrypted with a given passphrase, and the same on every install. RVSec also reported the `Cipher` key in `encode`; that key comes from this derivation, so the change below addresses both.

`encode` now fills a 16-byte array from `SecureRandom`, uses it as the PBKDF2 salt, and writes it in front of the IV and ciphertext. `APP_SALT` is still used: it is now passed to `Cipher.updateAAD`, so messages remain tied to the build's value. `decode` reads the salt from the message. If that fails authentication, it falls back to the earlier layout (IV + ciphertext, salt = `APP_SALT` + passphrase), so messages made by earlier versions and stored in history still decode. That fallback still builds `PBEKeySpec` with the old fixed salt, so RVSec will still report it whenever an older message is decoded.

Messages encoded with this change are longer and use a layout that earlier app versions cannot decode, so anyone you send them to needs the updated app. Decoding an older message now costs one extra key derivation.

I built the debug APK with the project's build script and it succeeded. I did not run tests (the project has none) or try it on a device. For the reviewer: I kept `APP_SALT` as authenticated data rather than dropping it; dropping it would be simpler but would make messages portable across builds with different values.
