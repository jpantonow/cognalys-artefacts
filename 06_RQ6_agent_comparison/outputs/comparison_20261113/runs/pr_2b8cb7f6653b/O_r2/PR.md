# Randomize the key derivation salt for each message

Generate a fresh 16-byte salt for each encryption and store it with the IV and ciphertext. Previously, the salt depended only on the shared key and build constant, allowing password-guessing work to be reused across messages using the same key. This follows the [PBKDF2 salt guidance](https://www.rfc-editor.org/rfc/rfc8018.html#section-4.1). The shared key remains the password input, and the encryption IV is still generated independently.

New messages use a `v2:` prefix followed by the Base64-encoded salt, IV, and authenticated ciphertext. Existing unprefixed messages still decode using their original key derivation. Older app versions cannot read new messages, so recipients need to update. Format validation now checks both layouts, including the authentication tag length.

All six regression tests passed with `:app:testDebugUnitTest`, covering random salt and IV generation, salt-based decryption, Unicode and empty messages, legacy decoding, wrong passwords, tampering, and malformed input.

The debug APK build passed using `/home/antonow/comparison_20261113/bin/build_check` with a writable local Android user directory.
