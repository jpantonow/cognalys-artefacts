# Generate a fresh key derivation salt for each message

Generate a random salt for each new encrypted message and include it in a versioned message format. This prevents messages using the same shared key from always deriving the same encryption key and makes precomputed password guessing across messages less useful.

Continue to decrypt existing messages using the original derivation. Older app versions cannot decrypt newly encoded messages, so both parties need the updated app to exchange them.
