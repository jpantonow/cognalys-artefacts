# Read Android keystore secret keys with KeyStore.getKey

In `SecretService.getAndroidSecretKey` I loaded the AndroidKeyStore `KeyStore`, called `getEntry(alias, null)` and then took the `SecretKey` out of the returned `SecretKeyEntry`. RVSec, a runtime checker for Java crypto API usage, reported this call sequence on the `KeyStore` object, because it expects a key read to go through `getKey`.

This change reads the key with `androidKeyStore.getKey(alias, null)` and keeps the existing fallback: if the result is not a `SecretKey` (missing alias or another entry type), `initAndroidSecretKey` creates it as before. `getServerPrivateKey` in the same file already reads its key this way. This is a small change made because RVSec reports the call. For an AndroidKeyStore AES key I expect both calls to return the same key, so behaviour should be unchanged.

The project builds (`build_check` passed). I did not run the tests or try it on a device, so please check that existing keys still load after an app update.
