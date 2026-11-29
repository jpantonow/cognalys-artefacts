# No action needed for the stored decryption IV

The Android encryption path initializes AES-GCM without supplying an IV, then prefixes the cipher-generated IV to the ciphertext. Both key-generation paths retain Android Keystore's default requirement for randomized encryption. This follows [Android's documented approach](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec.Builder#setRandomizedEncryptionRequired(boolean)) for generating a random IV and storing it with the ciphertext.

Decryption reads the original 12-byte IV from that prefix and uses it with a 128-bit authentication tag. It must reuse the encryption IV to authenticate and recover the plaintext; generating a new random IV during decryption would make existing data unreadable. Reading the IV from storage does not demonstrate unsafe IV generation. No source change or maintainer report is warranted for this finding.

A standalone JVM check confirmed a stored-IV round trip, different generated IVs on successive encryptions, and authentication failure after changing the IV. This did not exercise Android Keystore. No app build or device test was run.
