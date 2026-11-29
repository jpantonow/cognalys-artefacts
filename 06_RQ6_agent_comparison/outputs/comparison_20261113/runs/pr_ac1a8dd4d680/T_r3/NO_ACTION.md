# No action needed

The Android Keystore is loaded before its entry is retrieved. Passing null as the protection parameter when retrieving a key is supported by Android, and a missing entry is handled by generating a key. The observed report does not establish a problem with this sequence.

See the [Android Keystore documentation](https://developer.android.com/privacy-and-security/keystore) and the [key protection reference](https://developer.android.com/reference/android/security/keystore/KeyProtection).
