# Use a random IV when encrypting SSH private keys

When a key pair is saved with a passphrase, `Encryptor.encrypt` builds an `IvParameterSpec` for the AES/CBC cipher from the second half of the iterated SHA-256 digest of the passphrase and salt. RVSec reported that IV as not coming from a random source. It is now filled by `SecureRandom` and returned to the caller. The key derivation is unchanged, and I did not touch the `SecretKeySpec` call.

The IV has to be stored to decrypt later, so `PubKeyUtils.encrypt` now writes a version byte, the salt, the IV and the ciphertext. `PubKeyUtils.decrypt` still reads the old salt-plus-ciphertext layout, which `Encryptor.decrypt` handles as before. Old data is recognised by its length, which is always 8 bytes past a multiple of 16, and the new layout never has that length. Keys saved by this version cannot be read by older app versions.

I added a `decrypt` overload that takes the stored IV. The project builds with this change (`build_check` passed). I did not run the app or add a test, because the module has no unit-test source set. A reviewer may want to save a passphrase-protected key and connect with it, then do the same with a key saved by the previous version.
