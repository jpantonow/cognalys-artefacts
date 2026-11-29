# No maintainer action needed

The key lookup selects `AndroidKeyStore`, calls `load(null)` before `getEntry(alias, null)`, and reuses the stored secret key when present. This matches the sequence in the [Android keystore documentation](https://developer.android.com/privacy-and-security/keystore#WorkWithEntries). Loading with a null parameter initializes access to the system keystore; it does not erase stored keys.

Android explicitly supports retrieving secret-key entries with null protection parameters, as shown in its [entry retrieval implementation](https://android.googlesource.com/platform/libcore/+/refs/heads/android14-release/ojluni/src/main/java/java/security/KeyStoreSpi.java). Missing keys are generated through the Android keystore provider, which stores them without a separate save call. The reported call-sequence mismatch does not establish an API misuse here, so no source change or maintainer report is warranted.
