# No maintainer action needed

The credential encryption code obtains an Android Keystore instance and calls `load(null)` inside its lazy initializer before any `getEntry` lookup. Later lookups reuse that initialized instance. If initialization throws, the lookup is not reached. An existing secret key is reused; a missing key is generated with the Android Keystore provider.

This follows Android's documented usage: its [keystore guide](https://developer.android.com/privacy-and-security/keystore#UsingAndroidKeyStore) shows `load(null)` followed by `getEntry(alias, null)`. The [API reference](https://developer.android.com/reference/java/security/KeyStore#getEntry(java.lang.String,%20java.security.KeyStore.ProtectionParameter)) permits a null protection parameter and returns null for a missing alias. The reported call sequence does not establish an application defect, so no source change or maintainer issue is warranted.
