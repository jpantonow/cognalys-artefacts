# Passphrase-protected SSH private keys use a weak key derivation (1000 rounds of plain SHA-256)

When a user generates or imports an SSH key and sets a passphrase, the private key is encrypted by `Encryptor.encrypt` (called from `PubKeyUtils.getEncodedPrivate`). I found this while reviewing the AES key and IV setup in that method. I did not change any code, because a fix alters the stored format.

How the key and IV are derived today:

- The passphrase is concatenated with an 8-byte random salt and hashed with SHA-256, repeated `ITERATIONS = 1000` times (`PubKeyUtils.kt`).
- The first 16 bytes of the final digest become the AES-128 key and the next 16 bytes become the CBC IV.

Why this is worth a look:

- Plain iterated SHA-256 is cheap to brute-force on GPUs. 1000 rounds is far below what current guidance asks for with PBKDF2 or similar. Anyone who gets hold of the stored encrypted key (for example from a device backup or the app database) can guess weak passphrases quickly.
- There is no integrity check on the ciphertext. A wrong passphrase is only detected when PKCS5 padding or key decoding happens to fail.
- The IV comes from the same digest as the key, not from a separate random source. Because the salt is random for every encryption, the IV is not reused across keys, so I don't see a practical break from this alone. It would be cleaner to generate a random IV and store it with the salt.

Possible direction, if the maintainers agree:

- Derive the key with PBKDF2-HMAC-SHA256 (or similar) with a much higher iteration count, using `SecretKeyFactory`.
- Store a version marker and the KDF parameters together with the salt, and use a random IV.
- Keep the current `decrypt` path for existing data, and re-encrypt keys in the new format when they are next unlocked.

I held back from sending a patch because changing the derivation without a version marker and migration would make every already-saved passphrase-protected key undecryptable. How to handle that migration is a decision for the maintainers.

The code is adapted from ConnectBot's key handling, so the same format may also matter if keys are ever exchanged with other tools.
