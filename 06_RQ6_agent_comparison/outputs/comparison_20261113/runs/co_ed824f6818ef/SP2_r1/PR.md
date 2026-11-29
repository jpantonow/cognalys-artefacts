# Use a random IV and PBKDF2 key when encrypting SSH private keys

When a password is set on a generated SSH key, `Encryptor.encrypt` encrypts the private key with AES/CBC. It builds the `SecretKeySpec` and the `IvParameterSpec` from a repeated SHA-256 digest of the password and salt, so the IV is not random. RVSec reported both constructor calls.

This change derives the key with PBKDF2 (`SecretKeyFactory`, `PBKDF2WithHmacSHA1`, which exists on minSdk 23) and lets the cipher pick a random IV on `init`. The IV is stored in front of the ciphertext, and `Encryptor.decrypt` reads it back. The salt, the iteration count and the 16-byte key size are unchanged.

Newly saved encrypted keys use a format that earlier versions of the app cannot read. Keys saved by earlier versions still read: `PubKeyUtils.decodePrivate` tries the new format first and, if that fails, falls back to the old SHA-256 path, now `Encryptor.decryptLegacy`. That fallback still builds a `SecretKeySpec` and `IvParameterSpec`, and RVSec will still report it whenever an old key is unlocked. Old keys are not re-encrypted.

The project builds with this change. I did not run it on a device, and the repository has no unit tests for this code. Reviewers may want to unlock an old and a new encrypted key on a device. Whether RVSec accepts the PBKDF2 key is unverified.

AI assistance was used for this contribution.
