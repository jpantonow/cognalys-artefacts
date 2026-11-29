# Read Android keystore secret keys with KeyStore.getKey

In `SecretService.getAndroidSecretKey` the app loads the AndroidKeyStore `KeyStore` and reads the AES key for an alias with `getEntry(alias, null)`, then unwraps the `SecretKeyEntry`. If nothing is stored under the alias, it generates a new key. RVSec, a runtime checker for Java crypto API usage, reported this call sequence on the `KeyStore` object.

This change reads the key with `getKey(alias, null)` and casts the result to `SecretKey`. If the alias is missing or isn't a key, `getKey` returns null, which the Android docs describe as "null if the given alias does not exist or does not identify a key-related entry". The existing fallback to `initAndroidSecretKey` then runs exactly as before. The change is a different read call, not a new behaviour. Only the key read changes. Key generation, the alias names and what callers get back are the same, and nothing stored changes format.

The project builds (debug assembly passed). I did not run the tests or try it on a device. The reviewer might check on a device that existing installs still read their stored keys.
