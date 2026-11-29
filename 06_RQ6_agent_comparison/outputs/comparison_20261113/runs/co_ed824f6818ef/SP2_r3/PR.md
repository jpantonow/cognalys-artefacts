# Use a cipher-generated IV when encrypting SSH private keys

When a key pair has a password, `Encryptor.encrypt` runs AES/CBC over the private key. It took the IV from the second half of an iterated SHA-256 digest of password and salt, and passed it to `IvParameterSpec`. RVSec reported that call because it saw no randomly generated IV there.

Now `encrypt` calls `Cipher.init` without an IV, so the cipher generates one. It returns that IV in front of the ciphertext. `PubKeyUtils` stores a one-byte format marker, the salt, then IV and ciphertext. The key derivation is unchanged.

Keys encrypted by this version cannot be read by older versions of the app. Keys saved earlier are salt plus ciphertext, so their length is 8 modulo 16. `PubKeyUtils.decrypt` sends those down the old path, which `Encryptor.decrypt` still serves unchanged. New data has the marker and a different length. The new reader is `Encryptor.decryptWithIv`.

The project builds with this change. I added no tests because the module has no unit-test source set. I did not try it on a device or with existing stored keys, so a reviewer should check unlocking an old key and a new one. AI assistance was used for this contribution.
