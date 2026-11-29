# Read Android keystore secret keys with getKey

In `SecretService.getAndroidSecretKey`, Java `KeyStore.getEntry` retrieves keys used to encrypt the master key, salt, stored master password, token key and data passed between screens. RVSec reported an invalid call sequence against its rule. I switched this read to `getKey(alias, null)`, keeping the `SecretKey` check and existing generation fallback.

I made this change to address RVSec’s report; I found no security impact from the original read. Android [documents this form for AES keys](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec). Existing aliases, key protection and ciphertext formats are preserved.

I built the app with the supplied `build_check`, using a writable `ANDROID_USER_HOME` for debug signing. I added no unit test because retrieval depends on Android’s provider. Tests, device checks for first use, existing vaults and biometrics, and another RVSec run remain outstanding.
