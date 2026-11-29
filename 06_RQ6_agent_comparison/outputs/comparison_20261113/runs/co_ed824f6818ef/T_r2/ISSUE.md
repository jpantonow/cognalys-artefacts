# Strengthen protection of stored SSH private keys

Password-protected SSH private keys use an encryption key and IV derived from the password and an eight-byte random salt using 1,000 rounds of SHA-256. This makes offline password guessing relatively inexpensive if the stored data is obtained. The AES-CBC ciphertext is also unauthenticated, so changes to it cannot be reliably detected.

Please consider a versioned storage format using a suitably costly password-based key derivation function and authenticated encryption with a fresh random nonce. Existing encrypted keys need a compatible read and migration path so that users do not lose access to them. Keys already stored in the old format would remain exposed to these weaknesses until they are re-encrypted.
