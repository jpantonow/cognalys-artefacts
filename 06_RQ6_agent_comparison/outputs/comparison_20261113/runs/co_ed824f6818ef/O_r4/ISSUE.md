# Strengthen password derivation for stored SSH private keys

Password-protected SSH private keys use a custom derivation consisting of 1,000 SHA-256 rounds. Each round hashes the previous result concatenated with an eight-byte random salt, and the final digest supplies the AES key and IV. Someone who obtains the saved encrypted key data can test password guesses offline, with each guess costing only 1,000 SHA-256 evaluations. Weak passwords can therefore leave SSH private keys vulnerable to guessing.

Please replace this derivation with a standard password-based key derivation function and a work factor calibrated for supported Android devices. [NIST's guidance for password-based storage encryption](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-132.pdf) specifies PBKDF2 and recommends choosing the largest iteration count compatible with acceptable unlock time.

A fix needs a versioned storage format and a migration plan. Existing encrypted payloads contain only the eight-byte salt followed by ciphertext; they do not record the derivation or iteration count. Changing the current derivation in place would make saved keys unreadable even with the correct password. Preserve legacy decryption and consider upgrading entries after a successful unlock, with compatibility tests for existing saved keys.
