# Use a fresh KeyGenerator for each key-spec tier in the vault

In `KeystoreSecretVault.getOrCreateKey` I found that one `KeyGenerator` (AES, AndroidKeyStore) is created up front. The tier loop then calls `init(spec)` on it again for every fallback tier. A tier that fails (for example StrongBox being unavailable) therefore leaves the same generator being initialised a second time before `generateKey()`. RVSec reported that call sequence.

The change moves `KeyGenerator.getInstance(...)` inside the loop, so each tier gets its own generator and runs one `init(spec)` and one `generateKey()`. The specs, the tier order, the alias, and the error handling are unchanged, and `getInstance` stays outside the `try`, as before. Existing keys and sealed data are not touched.

I haven't checked whether RVSec's report on `seal` changes. That key may also come from the Keystore lookup rather than from a generator. The project builds (`assembleDebug` passed). I didn't run tests or try it on a device. A tier fallback needs a device without StrongBox to exercise.
