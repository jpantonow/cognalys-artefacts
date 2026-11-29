# Read Android keystore secret keys with getKey

`CryptoManager.getOrCreateKey` currently uses `java.security.KeyStore.getEntry` to retrieve the AES key that encrypts MQTT usernames/passwords and the OpenCelliD API key in preferences. RVSec reported an invalid call sequence for this read. I switched it to `getKey(alias, null)`, retaining the secret-key cast and key-creation fallback.

I made this change to address the sequence report; [Android documents both retrieval methods](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec). The same key alias and encryption format remain in use, so existing credentials need no migration.

I ran the build check successfully for `assembleCdrDebug`, using a writable `ANDROID_USER_HOME` for debug signing. I added no unit test because this changes Android provider access only. Device checks should cover first-use encryption and credentials saved before updating. I have not run tests or rerun RVSec.
