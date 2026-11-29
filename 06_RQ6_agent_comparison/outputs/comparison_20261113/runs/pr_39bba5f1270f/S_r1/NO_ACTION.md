# No action: the IV warning on the decrypt path is a false positive

The checker flagged `SecretEncryption.decrypt` (Android actual in `commons/src/androidMain/.../SecretEncryption.android.kt`) because the IV passed to `GCMParameterSpec` was not seen coming from a random source.

That is expected for decryption. GCM decryption has to use the same IV that was used to encrypt. `decrypt` reads it from the first 12 bytes of the stored blob, so it cannot be freshly random. A random IV there would make every decryption fail.

The randomness requirement applies to `encrypt`, and that path is fine. It calls `cipher.init(Cipher.ENCRYPT_MODE, key)` without supplying an IV. The AndroidKeyStore provider then generates a fresh random 12-byte IV for each operation, and by default it refuses caller-supplied IVs for these keys. `encrypt` reads that IV back from `cipher.iv` and prefixes it to the ciphertext. The desktop actual works the same way with the standard JCE provider, which also generates a random IV when none is given.

The rest of the design is sound. The key is created without `setRandomizedEncryptionRequired(false)`, so the keystore keeps enforcing random IVs. The tag length is 128 bits, and each thread has its own `Cipher`.

I changed no code, so I did not run the build. Opening a pull request or issue would only add noise for the maintainers.
