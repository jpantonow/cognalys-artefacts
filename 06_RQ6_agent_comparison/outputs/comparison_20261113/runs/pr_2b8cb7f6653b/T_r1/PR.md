# Use a random salt for each encrypted message

Generate a fresh random salt for password-based key derivation and include it in each new encrypted message. This prevents messages using the same shared value from deriving the same key and makes precomputed password attacks less reusable across messages.

Existing messages can still be decrypted with their original shared value and app build salt. Newly encrypted messages use a versioned format that older app versions cannot decrypt, so recipients need to update. The shared value should still be hard to guess.

The debug build passed. I also checked round trips, distinct salts, wrong passwords, tampering, and decryption of the previous message format using a local JVM harness.
