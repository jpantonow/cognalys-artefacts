# Generate an IV and derive the private-key encryption key

Today `Encryptor.encrypt` splits a password-and-salt digest into the AES key and IV used to encrypt an encoded SSH private key. RVSec reported the `SecretKeySpec` and `IvParameterSpec` calls without usable details. I changed the key to use the platform's password-based key derivation and generate a fresh IV independently for each encryption.

I store the IV with the ciphertext and keep the old decryption path for existing keys. Older app versions cannot read newly encrypted keys. The old constructors remain in `Encryptor.decrypt` when reading older keys and may also be reported by RVSec.

The app build and focused unit tests pass. Please check on Android devices, with existing stored keys, and with RVSec; other consumers of these records may also need review. The encryption code was copied from another project, so this change may also belong upstream. I chose a new marked format; retaining the old format is the alternative.
