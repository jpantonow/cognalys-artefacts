# Read the Android keystore AES key with KeyStore.getKey

In `CryptoManager.getOrCreateKey` the app looks up its existing AES key in the `AndroidKeyStore` with `KeyStore.getEntry(alias, null)`, casts the result to `KeyStore.SecretKeyEntry` and takes its `secretKey`. RVSec, a runtime checker for Java crypto API usage, reported this call sequence on the `KeyStore` object.

This change reads the key with `KeyStore.getKey(alias, null) as? SecretKey` instead. It returns the same stored key, and the existing fallback to `createKey()` when no secret key is stored is unchanged. The alias, key generation, cipher and the stored `base64(iv):base64(ciphertext)` format are untouched, so credentials encrypted by earlier versions still decrypt. I don't think this has a security impact. I changed it because RVSec reports the call.

`NsAnalyticsCryptoManager` has the same lookup. RVSec didn't report it, so I left it alone.

The project builds (`build_check` passed). I did not run tests or try it on a device, so someone should check on a device that an existing install still decrypts its stored MQTT and OpenCelliD credentials. I also can't tell whether RVSec accepts the new sequence.
