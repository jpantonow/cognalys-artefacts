# Label TOTP keys with the selected HMAC algorithm

Use the selected HMAC algorithm when constructing the key so providers receive a key labeled for its intended use. Keep SHA-1 support because existing TOTP profiles depend on the configured algorithm to produce compatible codes.

Fix the RFC 6238 test loop to exercise every timestamp for all three supported algorithms. The debug build and unit tests pass.
