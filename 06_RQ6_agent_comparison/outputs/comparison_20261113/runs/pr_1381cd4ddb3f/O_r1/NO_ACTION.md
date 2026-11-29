# No maintainer action needed

The key lookup uses AndroidKeyStore and calls `load(null)` before `getEntry(alias, null)`. It reuses an existing secret key or generates one through the same provider when no secret-key entry is found. The lookup is initialized before use.

Android's [Keystore guide](https://developer.android.com/privacy-and-security/keystore) documents this loading and retrieval sequence. The [Android implementation](https://android.googlesource.com/platform/prebuilts/fullsdk/sources/+/88c7ff1cd72d6305ec59f97aadc2198cc2dc3592/android-34/java/security/KeyStoreSpi.java) also explicitly allows a null protection parameter when retrieving secret keys. The reported sequence therefore does not establish an application defect, and no source change or maintainer report is warranted.
