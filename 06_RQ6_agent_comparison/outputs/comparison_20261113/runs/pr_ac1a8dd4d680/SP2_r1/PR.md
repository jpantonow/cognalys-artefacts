# Read the Keystore master key with KeyStore.getKey

`CryptoManager.getOrCreateKey()` looks up the AES key that encrypts the stored MQTT and OpenCelliD credentials by calling `KeyStore.getEntry(alias, null)` on the `AndroidKeyStore` and casting the result to `SecretKeyEntry`. RVSec, a runtime checker for Java crypto API usage, reported this call sequence on the `KeyStore` object, because it expects keys to be read with `getKey` after `load`.

This change reads the key with `keyStore.getKey(KEY_ALIAS, null) as? SecretKey` and falls back to `createKey()` when nothing is there, as before. It returns the same Keystore-backed key for the same alias, so existing encrypted values still decrypt and nothing stored changes. The change was made because RVSec reports the call; I found no weakness in the old code.

The project builds (`build_check` passed). I did not run the app or any tests, and have not checked whether RVSec accepts the new sequence. `NsAnalyticsCryptoManager` has the same `getEntry` pattern but was not reported, so I left it alone; the same one-line change would apply there if you want it.
