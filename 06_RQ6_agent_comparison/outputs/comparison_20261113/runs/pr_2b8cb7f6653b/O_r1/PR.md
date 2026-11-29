# Use a fresh random salt for each encrypted message

The derivation salt currently depends only on the build constant and the shared secret. Reusing a secret therefore reuses the encryption key and lets password-guessing work be shared across messages. This change generates a fresh 16-byte salt with SecureRandom for each encryption and stores it alongside the IV and authenticated ciphertext.

New messages use a `v2:` prefix followed by the Base64-encoded salt, IV, and ciphertext with its authentication tag. Decoding still supports existing messages with the original derivation and build salt. Older app versions cannot decode new messages. Format validation checks that both formats contain a complete IV and authentication tag.

All seven regression tests pass, covering round trips, independent derivation from the stored salt, fresh salts and IVs, legacy decoding, wrong passwords, tampering, and malformed input. The app builds successfully with `build_check`.
