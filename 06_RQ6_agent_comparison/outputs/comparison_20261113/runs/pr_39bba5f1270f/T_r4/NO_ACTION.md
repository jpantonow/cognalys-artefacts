# No action

Encryption initializes AES-GCM without supplying an IV, so the Android keystore provider generates one for each encryption. The app prefixes that IV to the ciphertext and reads it back during decryption.

Decryption must use the same IV as encryption; generating a new one there would prevent the authentication check from succeeding. The reported observation does not identify a defect that needs a maintainer change.
