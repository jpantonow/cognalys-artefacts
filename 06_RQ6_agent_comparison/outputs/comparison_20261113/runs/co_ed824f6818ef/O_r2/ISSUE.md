# Strengthen password protection for saved SSH private keys

Generating an SSH key with a nonempty password encrypts the private key using a custom derivation: SHA-256 of the UTF-8 password plus an eight-byte random salt, followed by repeated hashing with the same salt for 1,000 rounds total. The final digest is split into a 16-byte AES key and a 16-byte CBC initialization vector. Anyone who obtains the saved encrypted key can test password guesses offline, with each guess requiring only 1,000 SHA-256 operations and a decryption. This provides limited resistance to guessing weak passwords.

Please use a standard password-based key derivation function with a work factor calibrated for supported devices. [RFC 8018](https://datatracker.ietf.org/doc/html/rfc8018#section-5.2) specifies PBKDF2, and its [iteration-count guidance](https://datatracker.ietf.org/doc/html/rfc8018#section-4.2) calls for the highest cost acceptable to users.

The saved encrypted bytes contain only the salt followed by ciphertext, with no format version or derivation parameters. This needs a migration design before changing the encryption code: new records should identify their format and parameters, existing records should remain decryptable, and migration should happen after a successful unlock. Simply changing the hash loop or IV generation would prevent users from unlocking previously saved keys.
