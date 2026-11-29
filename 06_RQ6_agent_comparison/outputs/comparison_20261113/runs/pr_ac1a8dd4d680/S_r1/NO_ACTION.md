# No action: key-store usage in CryptoManager is correct

The runtime checker flagged the sequence of key-store calls made from `CryptoManager.getOrCreateKey`. I read the code and found nothing to change, so I'm not sending an issue or a PR.

The code does this:

1. It opens the `AndroidKeyStore` provider with `KeyStore.getInstance("AndroidKeyStore")` and calls `load(null)`.
2. It looks up the alias with `getEntry(KEY_ALIAS, null)`.
3. If no entry exists, it generates an AES-256 GCM key with `KeyGenerator` and `KeyGenParameterSpec`. The key is created inside the keystore and its purposes are limited to encrypt and decrypt.
4. Encryption lets the keystore pick a random IV. Decryption passes the stored IV in a `GCMParameterSpec`.

This is the pattern Android's documentation prescribes for the hardware-backed keystore. In this pattern `load(null)` and the `null` protection parameter are required. The `AndroidKeyStore` provider has no password or file, and the key material never leaves the secure environment.

I think the checker's generic key-store model assumes a file-based store such as JKS or PKCS12, with a stream and a password. The call order here is fine for that provider. The report is most likely a mismatch with that model and not a flaw in the app.

The only way to satisfy such a model would be to switch to a password-protected software keystore. That would store the master key less securely, so it would be a regression.

I did not run the build, because no source file was changed.
