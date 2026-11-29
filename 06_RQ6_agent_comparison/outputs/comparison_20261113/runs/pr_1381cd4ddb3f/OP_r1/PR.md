# Read Android keystore secret keys with getKey

`SecretService.getAndroidSecretKey` currently reads Java `KeyStore` entries with `getEntry` to obtain keys protecting the vault salt, master key, stored master password and token key. RVSec reported that this read falls outside its expected call sequence. I replaced the entry extraction with `getKey(alias, null)`, preserving the fallback that creates a missing secret key.

I made this change for RVSec's report; I found no security impact from the existing lookup. [Android's AES/GCM example](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec) also uses `getKey`. Existing aliases, biometric restrictions and ciphertext formats remain unchanged.

The app builds with `build_check` after pointing `ANDROID_USER_HOME` at a writable temporary directory. Tests were not run; I added none because retrieval depends on Android's provider. Device checks with existing vaults and biometric unlock, and another RVSec run, remain outstanding.
