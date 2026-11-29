# Read Android keystore secret keys with KeyStore.getKey

`SecretService.getAndroidSecretKey` loads the `AndroidKeyStore` `KeyStore` and reads the AES key for an alias with `getEntry(alias, null)`, then unwraps the `SecretKeyEntry`. If nothing usable is stored, it generates a new key. RVSec, a runtime checker for Java crypto API usage, reported this call sequence because a `KeyStore` read is expected to use `getKey` after `load`.

I changed it to `androidKeyStore.getKey(alias, null) as? SecretKey`, keeping the same fallback to `initAndroidSecretKey`. For an `AndroidKeyStore` secret key both calls return the same key, so I expect no change in behaviour. The change is mainly there to match what RVSec looks for. No caller catches an exception specific to `getEntry`.

The project builds with this change (debug build). I didn't run the tests or try it on a device, so a reviewer may want to check key lookup on a real device. AI assistance was used for this contribution.
