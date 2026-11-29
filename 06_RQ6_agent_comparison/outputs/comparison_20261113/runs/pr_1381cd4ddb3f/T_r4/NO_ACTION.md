The Android keystore is loaded before the entry is retrieved. Android documents `getEntry(alias, null)` as a supported way to retrieve a secret key, and the code generates a key when no secret-key entry is found. The reported sequence therefore does not identify a problem requiring a maintainer report or code change.

See the [Android key protection documentation](https://developer.android.com/reference/android/security/keystore/KeyProtection).
