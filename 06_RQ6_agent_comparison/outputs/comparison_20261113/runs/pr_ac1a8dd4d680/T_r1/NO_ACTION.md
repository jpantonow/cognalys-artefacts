# No action

The Android Keystore is loaded before the app looks up the key. If the key is absent, the app generates an AES key in the same keystore; otherwise it reuses the existing key. Android's [keystore documentation](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec) supports loading the keystore and retrieving a key with `getEntry` and a null protection parameter.

The reported sequence does not establish a defect in this usage, so there is no change or issue to send to the maintainers.
