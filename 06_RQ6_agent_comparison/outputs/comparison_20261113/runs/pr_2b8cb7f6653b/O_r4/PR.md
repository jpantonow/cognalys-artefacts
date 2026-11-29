# Use a random derivation salt for each encrypted message

The entered “Salt” acts as a password, but the derivation salt currently depends only on that password and a build-time constant. Generate a fresh 16-byte random salt for each encryption, following [NIST’s salt guidance](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-132.pdf), so repeated passwords produce independently derived keys.

Store the salt with the IV and ciphertext in a versioned message. Keep decoding support for existing messages and reject unsupported versions and truncated payloads. Older app releases will need an update to read new messages.

The debug APK build and all eight regression tests passed. Tests cover legacy compatibility, round trips, fresh salts and IVs, wrong passwords, tampering, and malformed messages.
