# No action needed for the stored decryption IV

The Android encryption path lets the Keystore cipher generate a fresh IV and prefixes it to the ciphertext. Both key-generation paths retain Android's default requirement for randomized encryption, which ensures random IVs for GCM. See the [Android Keystore documentation](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec.Builder#setRandomizedEncryptionRequired(boolean)).

Decryption reads the original 12-byte IV from that prefix and uses it with a 128-bit authentication tag. It must reuse the IV from encryption; generating a new one during decryption would prevent authentication and recovery of the saved data. Reading an IV from storage does not indicate that encryption used a predictable IV.

The reported observation does not establish a defect, so no code change or maintainer issue is warranted. This assessment is based on source review and the documented API behavior; no build or device test was run.
