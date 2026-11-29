# No action

The warning says the salt passed to the PBKDF2 key derivation in `WebAccessUsers` (`derive`) was not observed to come from a random source. I read the code and found no real problem, so I'm not sending anything to the maintainers.

Every salt that is stored with a new hash comes from `random()`. That function fills 24 bytes from `SecureRandom` and hex-encodes them. It is used in all four places where a hash is created:

- the first admin account
- the legacy-account migration
- `add`
- `resetPassword`

The salt is saved with the account, and a new random salt is made on every password reset. The PBKDF2 parameters are fine: HMAC-SHA256, 210,000 iterations, and a 256-bit output.

The tool most likely lost track of the origin because the salt is passed as a hex string and then converted with `toByteArray()`. It can't follow the value through the string and the saved preferences. In `login`, `derive` gets the salt that was read back from storage. For an unknown username it gets a fixed all-zero string. That fixed value is deliberate: it makes the response take the same time whether or not the user exists, and the result is discarded. No hash is ever stored with it.

A code change would only silence the warning, so I haven't proposed one.
