# Use a freshly loaded Android key store for each key store operation

`SecretService` kept a single `KeyStore` object for the whole process and called `load(null)` on it at the start of nearly every operation (`getAndroidSecretKey`, `getServerPrivateKey`, `getServerPublicKey`, `removeAndroidSecretKey`, `generateRsaKeyPair`). So the same instance was re-initialised many times, and from several threads, while other calls were using it. A runtime check of the key store API flagged this: the sequence it saw in `getAndroidSecretKey` (a repeated `load` on an already-loaded instance, followed by `getEntry`) is not the usual create, load, use sequence.

This change replaces the shared instance with a small private helper, `loadAndroidKeyStore()`. It creates a new `KeyStore` for the "AndroidKeyStore" provider, loads it, and returns it. Each operation now gets its own loaded instance, so no object is reloaded or shared between threads. Which keys are read, created or deleted is unchanged.

In `generateRsaKeyPair` I removed the `load(null)` call. That function only uses the key pair generator, which talks to the provider directly, and it never read from the key store object.

I did not run the app on a device or emulator, so the new behaviour has not been exercised at runtime. I ran the project's debug build and it passed.

AI use: this contribution is AI-assisted.
