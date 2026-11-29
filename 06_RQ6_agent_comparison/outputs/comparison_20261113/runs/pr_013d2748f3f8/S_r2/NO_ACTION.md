No report to the maintainers.

The warning says that the key passed to `Cipher.init` in `CryptoManager.encrypt` was not seen being generated. The code does not have that problem.

`getKey()` first looks up the entry named "secret" in the `AndroidKeyStore`. It calls `createKey()` only if the entry is missing. `createKey()` uses `KeyGenerator` with a `KeyGenParameterSpec`, which gives AES/CBC/PKCS7 and randomized encryption. The key is generated once and persisted in the hardware-backed keystore, and every later run loads it from there.

So the checker most likely ran against an app install where the key already existed. In that case no `KeyGenerator` call happens in the run, and the checker has nothing to match the key against. That is the expected behaviour of this pattern, and it is the approach Android recommends. The key never leaves the keystore and is not hard-coded or derived from user input.

Changing the code to satisfy the checker would mean regenerating the key on every call, which would make previously encrypted data unreadable. That would be a regression. The other parts of the cipher usage also look fine: a fresh random IV is produced on each encryption and written ahead of the ciphertext, and decryption reads it back.

The warning is a false positive from the runtime check, so I am not proposing a change.
