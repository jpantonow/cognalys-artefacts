# No change needed for password salts

In `android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt`, account creation, legacy migration, and password resets each generate a fresh salt from 24 bytes supplied by `SecureRandom`. Hex encoding and conversion to bytes preserve that randomness. The salt is stored with the password hash and reused during login so the hash can be verified, including after an app restart.

The fixed salt of 48 zero characters is used only for dummy password derivation when the username does not exist. That path always rejects the login and never stores a password hash or creates a session. It still performs the expensive derivation before rejecting the request.

The reported observation does not establish an insecure salt for an account. No source change or maintainer report is warranted.
