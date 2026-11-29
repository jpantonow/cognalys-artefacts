# Generate an IV for encrypted SSH private keys

I found that Encryptor derives both the AES key and IV from a salted password digest when encrypting SSH private key bytes. RVSec reported the SecretKeySpec and IvParameterSpec calls without a usable message, so I could not corroborate its specific concern. I changed the key derivation to PBKDF2 and let Cipher generate a fresh IV, which is stored with the ciphertext.

Users with existing encrypted keys can still read them. Earlier app versions cannot read newly encrypted keys. The old SecretKeySpec and IvParameterSpec calls remain in Encryptor.decrypt for older records; RVSec can still report them when those records are read.

The app builds and the unit tests pass. Please check the new format on Android devices, with RVSec, and against any consumers outside this repository; this class was copied from another project, so the change may also belong upstream. I chose a new PBKDF2 and IV format while retaining the old reader; another versioned format is an alternative.
