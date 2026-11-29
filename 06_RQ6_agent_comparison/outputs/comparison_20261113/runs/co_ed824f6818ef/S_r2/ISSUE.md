# Passphrase-protected SSH keys use a weak, home-made key derivation (1000 rounds of SHA-256)

While running a runtime checker for crypto API usage against the app, it flagged the AES setup in `Encryptor.encrypt` (`app/src/main/kotlin/io/treehouses/remote/ssh/Encryptor.kt`). The AES key and the IV are both built directly from raw byte arrays, not from a standard key-derivation or random-IV source. The checker gave no further detail, so I read the code to see what is behind it.

What the code does today:

- `PubKeyUtils.getEncodedPrivate` encrypts a generated SSH private key with the user's passphrase. The result is stored in `PubKeyBean`, and `SSH.kt` decrypts it at connect time.
- `Encryptor` turns the passphrase into key material by hashing `passphrase || salt` with SHA-256, 1000 times (`ITERATIONS = 1000` in `PubKeyUtils`). The first 16 bytes of the digest become the AES-128 key. The next 16 bytes become the CBC IV.
- The salt is 8 random bytes, so the IV is not reused across encryptions. It is still derived from the passphrase, not drawn from a random source.

Why this matters: SHA-256 is cheap to compute, so an attacker who gets a copy of the stored key blob can try passphrases very quickly. 1000 rounds adds little protection against that. A standard password-based KDF (PBKDF2-HMAC-SHA256 with a much higher iteration count, or a memory-hard one such as scrypt or Argon2) would fix this. The scheme also has no integrity check (AES-CBC with PKCS5 padding and no MAC or AEAD), so a wrong passphrase may only show up as a padding error or as garbage key bytes.

This code was copied from the ConnectBot-derived `Encryptor.java`, so it is not a new regression.

Why I did not send a patch: changing the derivation changes the stored format. Keys that users have already saved could no longer be decrypted. A safe fix needs a design decision from the maintainers. One option is to add a version marker to the stored blob. Decryption would then keep the old path for legacy blobs and re-encrypt them with the new scheme after a successful unlock. Another option is to accept the limitation, since it only applies to keys saved with a passphrase.

Suggested direction, if you want to change it:

1. Add a format/version byte to the encrypted blob.
2. Derive the key with PBKDF2-HMAC-SHA256 (or similar) using a random salt and a high iteration count.
3. Use a random IV generated with `SecureRandom` and stored next to the salt. Consider AES-GCM so a wrong passphrase is detected reliably.
4. Keep decryption of the old format and migrate on the next successful unlock.

I'm happy to prepare a PR for this if you tell me which option you prefer.
