# No action

The Android Keystore is loaded before an entry is retrieved, and the loaded instance is reused for later lookups. A missing key is generated in the Android Keystore. Retrieving an entry with a null protection parameter is supported for Android Keystore keys, as described in the [Android documentation](https://developer.android.com/reference/android/security/keystore/KeyProtection). The reported sequence does not establish a problem that needs a maintainer change.
