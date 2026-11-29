# No action

The vault initializes an Android Keystore AES key generator with an AES-GCM specification before generating a key. If an attempt fails, it retries with a less restrictive Keystore specification; each attempt initializes the generator before generating the key.

The vault also reuses a key saved in Android Keystore, so encryption can use a key generated in an earlier app process. Encryption lets the provider generate a fresh IV and stores it with the authenticated ciphertext. The reported observations do not establish a cryptographic defect.
