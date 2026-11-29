# Strengthen protection of stored SSH private keys

Password-protected SSH private keys use a custom derivation with only 1,000 SHA-256 iterations and an 8-byte salt. Someone who obtains the stored ciphertext can test password guesses offline, and the low work factor makes those guesses relatively cheap.

The keys are encrypted with AES-CBC without authentication, so changes to the stored ciphertext cannot be reliably detected. Consider a versioned format using a standard password-based key derivation function with an appropriate work factor, a fresh random salt, and authenticated encryption. Existing encrypted keys need to remain readable and be migrated safely when the password is available.
