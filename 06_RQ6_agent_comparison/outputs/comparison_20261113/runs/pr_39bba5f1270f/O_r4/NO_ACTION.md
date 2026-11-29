# No action: decryption correctly restores the saved IV

No code change or issue is warranted for this finding. Android encryption initializes AES-GCM without supplying an IV, obtains the provider-generated IV, and stores it as a prefix to the ciphertext. Both key-generation paths retain Android Keystore's default requirement for randomized encryption. This follows [Android's documented guidance](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec.Builder#setRandomizedEncryptionRequired(boolean)).

Decryption extracts the original 12-byte IV from that prefix and uses it with a 128-bit authentication tag. It must use the same IV that encrypted the data; generating a new random IV during decryption would cause authentication to fail and make stored secrets unreadable. Reading the IV from storage does not indicate that it was generated insecurely. The reported observation therefore does not establish a cryptographic defect.

No source code was changed. A standalone JVM check confirmed successful decryption with the saved IV and authentication failure with a changed IV. No Android device test or app build was run.
