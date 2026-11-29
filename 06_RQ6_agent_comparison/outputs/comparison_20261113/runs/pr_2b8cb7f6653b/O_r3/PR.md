# Use a fresh random derivation salt for each encrypted message

Encoding currently derives the encryption key from the shared password and a salt made from a build constant and that same password. Reusing a password therefore lets password-guessing work be reused across messages. Generate a fresh 16-byte random salt for each message, independently of the GCM IV, following [OWASP's guidance on salts](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html#salting).

New messages use `salty:v2:` followed by Base64 containing the salt, IV, and authenticated ciphertext. Decoding still accepts the original format and uses its original derivation. Older app versions cannot decode new messages, so recipients need to update. Validation checks the required salt, IV, and authentication-tag lengths and rejects unknown versions.

Regression tests cover independent salts and IVs, derivation from the stored salt, Unicode and empty messages, legacy decoding, wrong passwords, tampering, and malformed input. The debug APK build and all five tests passed.
