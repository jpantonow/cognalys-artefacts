# Open a fresh, loaded Android key store per operation instead of re-loading a shared one

`SecretService` kept a single `KeyStore` instance for the whole process and called `load(null)` on it at the start of every operation (`getAndroidSecretKey`, `getServerPrivateKey`, `getServerPublicKey`, `removeAndroidSecretKey`, `generateRsaKeyPair`). The same object was therefore loaded over and over, and it was shared between threads, which call these methods concurrently.

The documented way to use a `KeyStore` is to create it with `getInstance`, call `load` once, and then read entries. A runtime check of the crypto API usage flagged `getAndroidSecretKey` for this reason: on the shared instance it saw `load` repeated, and `getEntry` after earlier calls, instead of that sequence.

This change replaces the shared field with a small private helper, `openAndroidKeyStore()`, that creates a new `KeyStore`, loads it, and returns it. Each operation now uses its own instance, so each one follows the standard order, and there is no longer a shared mutable key store object. The keys themselves live in the Android Keystore, not in the Java object, so key lookup, creation and deletion behave as before.

One small side effect: `generateRsaKeyPair` used to call `load(null)` on the shared key store without using it afterwards. That call is dropped, because `KeyPairGenerator` for the `AndroidKeyStore` provider does not need it.

I ran the debug build (`assembleDebug`) and it passed. I have not run the app or the instrumented tests on a device, so the behaviour on real hardware is untested. The reported sequence is a runtime-check finding and I have not re-run that check against this change.

AI use: this contribution is AI-assisted.
