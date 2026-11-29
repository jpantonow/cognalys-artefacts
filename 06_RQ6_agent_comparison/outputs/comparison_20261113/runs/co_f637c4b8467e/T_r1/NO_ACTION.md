No maintainer action is needed. Each account receives a fresh salt generated with `SecureRandom` when its password is created or reset. The salt is stored with the password hash and reused to verify login attempts.

For an unknown username, the app uses a fixed salt for a dummy derivation and rejects the login. That value is not used to store or verify an account password.
