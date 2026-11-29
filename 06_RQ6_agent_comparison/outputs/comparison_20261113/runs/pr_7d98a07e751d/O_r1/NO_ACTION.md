# No maintainer action warranted

The vault initializes the Android Keystore AES generator with a complete parameter specification before generating a key. Each fallback attempt still requests a 256-bit key authorized for encryption and decryption with GCM and no padding. Generation is attempted only after initialization succeeds, and encryption receives a key only after generation succeeds or an existing key is loaded. The reported call sequence does not establish incorrect initialization.

Loading an existing key from its Keystore alias is expected. Its generation may have happened in an earlier process, so a runtime checker need not observe a generation event for the key used during encryption. Android's [documented AES-GCM example](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec#example:-aes-key-for-encryption/decryption-in-gcm-mode) shows both parameter-based initialization and later retrieval of the saved key.

Encryption lets the provider generate the IV and stores it alongside the authenticated ciphertext for decryption. These reports provide no evidence of an application defect requiring a patch or maintainer report. No source changes were made.
