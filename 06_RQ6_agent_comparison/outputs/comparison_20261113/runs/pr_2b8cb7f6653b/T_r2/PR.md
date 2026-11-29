# Use a random salt for each encrypted message

Generate a fresh random salt for password-based key derivation for each new message and include it in a versioned message format. This prevents messages using the same shared key from deriving the same encryption key. Weak shared keys remain vulnerable to guessing.

Continue to decode messages in the original format. Recipients must update the app to decode newly encrypted messages; older versions cannot read the new format.

The debug app build passed. Added device tests for new and existing message formats, wrong keys, tampering, and truncation; these tests were not run because no Android device or emulator was available.
