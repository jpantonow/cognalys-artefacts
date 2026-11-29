# No action: the password-hashing salt is already random

The report says the salt passed to the PBKDF2 key spec in `WebAccessUsers.derive` was not seen to come from a randomized source. I read the code and this looks like a limit of the checker, not a defect in the app.

`derive` takes the salt as a hex string and calls `salt.toByteArray()` on it. Every call that creates or changes a stored hash gets that salt from `random()`. That function fills 24 bytes from `SecureRandom` and hex-encodes them. This covers adding a user, resetting a password, migrating legacy users and creating the initial admin. Each user gets their own salt, and the salt is saved with the hash. The iteration count is 210,000 and the key length is 256 bits, so nothing else looks weak.

The only other callers of `derive` are in the login path. It re-derives the hash using the salt saved for that user, so that value has to be the stored one and cannot be new. When the user is unknown, it uses a fixed dummy salt (`"0"` repeated 48 times). That dummy is never stored and never protects a real password. It only keeps the response time similar whether or not the account exists.

The checker most likely loses track of the randomness because the value is converted to a hex string, stored and read back, and then converted back to bytes. Changing the code to quiet the warning would not make it more secure, so I'm not sending a change or an issue to the maintainers.
