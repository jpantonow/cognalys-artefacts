No report to the maintainers: the runtime checker's warning is a false positive.

The warning is about the decrypt path of the at-rest encryption helper in `commons`. It says the IV passed to `GCMParameterSpec` was not seen coming from a random source.

That is expected. Decryption has to use the same IV that encryption used. The encrypt path never sets an IV. It calls `cipher.init(ENCRYPT_MODE, key)` and lets the provider generate a fresh 12-byte random IV for each call. On Android the AndroidKeyStore requires randomized encryption by default, so it would reject a caller-supplied IV anyway. The helper then writes that IV in front of the ciphertext (`iv + encrypted`). Decrypt reads the first 12 bytes back and passes them to `GCMParameterSpec` with a 128-bit tag. The desktop version in `SecretEncryption.jvm.kt` does the same.

Decrypt does not choose an IV, so it cannot reuse a nonce. A random source cannot be observed at that call, because the value is read from stored data. A stored IV can only matter for nonce reuse on the encrypt side, and that side relies on provider-generated IVs.

I found nothing to change, so there is no code change and no issue to file.
