# Randomize IVs and derive keys for saved private keys

Today `Encryptor` derives the AES key and IV from a password and salt before encrypting encoded SSH private keys. RVSec reported the `SecretKeySpec` and `IvParameterSpec` calls without a usable message. I changed new encryption to derive the key with PBKDF2 and generate the IV with `SecureRandom`; Android recommends a random IV stored with the ciphertext.

Newly saved encrypted keys cannot be read by earlier app versions. Keys saved by earlier versions still use the existing decryption path; RVSec may still report its spec constructors when that path runs. The project builds, and the focused round-trip and legacy-reader tests pass.

Please check the new format on devices, against RVSec, and with any consumers of exported or older data. This code credits an earlier project, so the change may also belong upstream. I chose a versioned suffix and PBKDF2 for new records; another compatible format could be used instead.
