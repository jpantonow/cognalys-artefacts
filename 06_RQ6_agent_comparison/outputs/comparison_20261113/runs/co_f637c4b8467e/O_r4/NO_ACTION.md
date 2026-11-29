# No action needed for password salts

Account creation, legacy account migration, and password resets each generate a fresh salt from 24 bytes filled by `SecureRandom`. The salt is stored as hexadecimal text with the password hash and reused during login so the hash can be verified. Converting that text to bytes preserves its randomness.

The fixed salt of 48 zero characters is used only for dummy password derivation when the username does not exist. That login always returns 401; the derived value is neither stored nor used to authenticate an account. The reported observation does not justify a code change or an issue.
