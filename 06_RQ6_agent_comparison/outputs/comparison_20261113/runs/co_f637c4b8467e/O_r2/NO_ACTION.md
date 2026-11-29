# No change needed for password salts

In `android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt`, account creation, legacy account migration, and password resets each generate a fresh salt from 24 bytes filled by `SecureRandom.nextBytes`. Hex encoding preserves that randomness. The salt is saved with the password hash and reused during login so the password can be verified, including after an app restart.

The fixed salt of 48 zero characters is used only for a dummy password derivation when the username does not exist. This performs password hashing work before rejecting the login; the result is never stored or accepted as an account credential. The observation does not establish a defect requiring a patch or issue.
