# No action needed for the vault API reports

The reported observations do not establish an API misuse. When creating a key, the vault selects AES from AndroidKeyStore, initializes the generator with Android's key-generation parameters, and calls generateKey only after initialization succeeds. Every fallback attempt supplies a new parameter specification with a 256-bit key size, GCM mode, and no padding. This follows the [documented Android key-generation pattern](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec).

When the alias already exists, the vault loads its secret key from Android Keystore. Android explicitly supports retrieving previously generated keys this way, so encryption need not have a key-generation event in the current runtime trace. Encryption also lets the provider generate the IV, as in Android's documented AES-GCM example.

These observations are consistent with limitations in tracing Android-specific initialization and persisted keys. Without the checker model and full trace, the exact cause cannot be confirmed. No source change or maintainer report is warranted from these findings alone. No build was run.
