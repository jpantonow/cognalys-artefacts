# Read Android keystore secret keys with getKey

In `SecretService.getAndroidSecretKey` I found that the AES key is read from the Android keystore with `KeyStore.getEntry(alias, null)`, followed by a cast to `SecretKeyEntry` and `.secretKey`. RVSec, a runtime checker for Java crypto API usage, reported that sequence of calls on the `KeyStore` object as one it does not accept. It expects the key to be read with `getKey`.

This change reads the key with `androidKeyStore.getKey(alias, null) as? SecretKey` and keeps the existing fallback to `initAndroidSecretKey` when nothing usable is stored under the alias. For a stored AES key, both calls return the same key, so the app should behave as before. The change is made because RVSec reports the call. I did not find a security problem in the old code. `getServerPrivateKey` in the same file already reads with `getKey(alias, null)`.

The project builds (`assembleDebug` passed). I did not run the tests or try it on a device. I did not touch the `load(null)` that runs on every call of this method, so RVSec may still report that part. Please check on a device that existing installs still find their keys.

AI assistance was used for this contribution.
