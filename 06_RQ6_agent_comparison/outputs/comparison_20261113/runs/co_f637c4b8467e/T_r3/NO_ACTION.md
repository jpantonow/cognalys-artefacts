# No action needed

New accounts, migrated accounts, and password resets use a fresh salt generated with `SecureRandom`. The salt is stored with the password hash and reused when checking a login, as required to reproduce the hash.

For an unknown username, the fixed salt is used only for a dummy derivation; it is not used to store a password. It keeps the password derivation in the failed login path.
