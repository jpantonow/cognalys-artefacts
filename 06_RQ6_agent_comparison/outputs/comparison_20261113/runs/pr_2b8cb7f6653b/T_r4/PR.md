# Use a random salt for each encrypted message

Generate a random salt for password-based key derivation for each new message and include it in the encoded output. This prevents messages using the same shared password from deriving the same key and makes precomputed password guesses less reusable.

The updated app can still decrypt existing messages. New messages use a different format, so recipients must update their app before decrypting them. Password strength remains important.
