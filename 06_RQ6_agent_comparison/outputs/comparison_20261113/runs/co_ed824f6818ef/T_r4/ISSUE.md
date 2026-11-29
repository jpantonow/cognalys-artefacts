# Strengthen protection for stored SSH private keys

Password-protected SSH private keys are encrypted using a key derived with 1,000 iterations of SHA-256. Someone who obtains the stored data can test password guesses offline relatively cheaply. The AES-CBC ciphertext also has no authentication, so changes to the encrypted data cannot be reliably detected.

Please consider a versioned storage format using a stronger password-based key derivation function and authenticated encryption. Existing keys will need to remain readable and be migrated when their passwords are available; simply changing the encryption parameters would make them inaccessible.
