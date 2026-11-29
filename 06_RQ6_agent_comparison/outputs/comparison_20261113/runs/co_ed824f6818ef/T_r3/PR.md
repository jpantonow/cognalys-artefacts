# Protect newly stored SSH private keys with authenticated encryption

Use a random salt and nonce, PBKDF2, and AES-GCM when encrypting new password-protected SSH private keys. This makes password guessing more expensive and detects changes to encrypted key data.

Continue to read existing encrypted keys using the original format. Existing keys are not automatically re-encrypted, and older versions of the app cannot read keys written in the new format.

The debug build and private-key storage unit tests pass. This contribution is AI-assisted.
