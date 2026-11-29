# No change needed for password salts

Account creation, legacy account migration, and password resets each generate a fresh salt from 24 bytes supplied by SecureRandom. The salt is stored as hexadecimal text alongside the password hash and reused during login so the same password can be verified, including after an app restart.

The fixed salt used for an unknown username only performs a dummy password derivation. That path always rejects the login and never stores its result as an account credential. The report therefore does not establish a password-salt defect, and no maintainer report or source change is warranted.
