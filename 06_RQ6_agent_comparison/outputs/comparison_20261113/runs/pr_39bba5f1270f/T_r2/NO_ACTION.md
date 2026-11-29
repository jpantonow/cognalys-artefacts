# No action

Encryption initializes AES-GCM without supplying an IV, allowing Android Keystore to generate one. The app prefixes that IV to the ciphertext and reads it back for decryption. Decryption must use the same IV as encryption; generating a new one there would prevent recovery of the data. No change is needed for this report.
