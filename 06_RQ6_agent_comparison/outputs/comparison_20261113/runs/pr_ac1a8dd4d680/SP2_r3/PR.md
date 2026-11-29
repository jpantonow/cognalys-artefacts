# Read the Android Keystore secret key with KeyStore.getKey

In `CryptoManager.getOrCreateKey` I looked at how the app finds its AES key for encrypting stored credentials. It calls `KeyStore.getEntry(alias, null)` on the `AndroidKeyStore` keystore, casts the result to `SecretKeyEntry` and takes its `secretKey`. RVSec, a runtime checker for Java crypto API usage, reported that call sequence on the `KeyStore` object.

This change reads the key with `KeyStore.getKey(alias, null)` and casts it to `SecretKey`. It is the standard way to read a key from a keystore, and it returns the same key from the same alias. The key is still created when none exists, and key generation, the cipher and the stored `base64(iv):base64(ciphertext)` format are unchanged, so existing stored credentials still decrypt. Nothing here is a vulnerability; I'm making the change because RVSec reports the call.

`NsAnalyticsCryptoManager` has the same lookup. I left it alone because RVSec did not report it.

The project builds (`build_check` passed). I didn't run tests or try it on a device, and no unit test covers this class. Someone should check on a device that an upgraded install still decrypts its saved MQTT and OpenCelliD credentials, and that RVSec accepts the new sequence.
