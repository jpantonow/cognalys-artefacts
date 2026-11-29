# Use a random IV when encrypting SSH private keys

`Encryptor.encrypt` builds an `IvParameterSpec` for AES/CBC from the second half of the iterated SHA-256 digest of the password and salt, so the IV is a function of the password rather than random. RVSec reported this `IvParameterSpec` construction. CBC expects an unpredictable IV per message (NIST SP 800-38A).

Now `encrypt` fills the IV from `SecureRandom` and returns it in front of the ciphertext. `PubKeyUtils.encrypt` writes a one-byte format marker, the salt, the IV and the ciphertext. `PubKeyUtils.decrypt` reads the IV back from the stored data. Data written by earlier versions has no marker and a length of 8 mod 16, which new data never has, so it still decrypts with the old derived IV. Keys encrypted by this version can't be read by older versions of the app.

The project builds with `build_check`. I did not run tests (the repo has none for this code) or try it on a device. A reviewer may want to save a key with a password, then unlock it, and unlock one saved before the change.
