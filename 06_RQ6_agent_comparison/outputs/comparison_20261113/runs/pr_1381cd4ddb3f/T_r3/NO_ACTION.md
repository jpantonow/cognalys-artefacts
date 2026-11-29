# No maintainer action

The app loads the Android keystore before looking up the key. Retrieving an entry with a null protection parameter is supported for Android keystore secret keys, and a missing entry returns null so the app can generate a key. The reported call sequence does not identify a defect that needs a change or report.

Reference: [Android keystore key protection documentation](https://developer.android.com/reference/android/security/keystore/KeyProtection).
