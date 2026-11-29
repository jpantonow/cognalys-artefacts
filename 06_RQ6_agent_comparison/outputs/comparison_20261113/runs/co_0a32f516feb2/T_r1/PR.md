# Label TOTP keys with the selected HMAC algorithm

Use the selected HMAC algorithm as the key's algorithm when generating time-based one-time passwords. This gives cryptographic providers a key labeled for its intended use while preserving SHA-1 support for services that require it.

Exercise all timestamps in the existing RFC 6238 test vectors for SHA-1, SHA-256, and SHA-512. The debug build and unit tests pass.
