# No action

Account creation, legacy account migration, and password resets generate a fresh salt with `SecureRandom` and store it alongside the password hash. Login reuses that stored salt to verify the password.

For an unknown username, login uses a fixed dummy salt to perform a password derivation before rejecting the request. This salt is not used to store a password hash, so it does not need to be random. No maintainer action is needed.
