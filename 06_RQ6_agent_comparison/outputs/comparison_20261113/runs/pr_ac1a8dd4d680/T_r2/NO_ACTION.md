The Android Keystore instance is loaded before it is used to look up the key. The lookup uses a null protection parameter, which Android documents for retrieving a keystore key. If the alias is absent, the app generates an AES key in the Android Keystore.

The reported observation does not identify a misuse that warrants a change or a report to the maintainers. See the [Android Keystore documentation](https://developer.android.com/privacy-and-security/keystore) and [key protection reference](https://developer.android.com/reference/android/security/keystore/KeyProtection).
