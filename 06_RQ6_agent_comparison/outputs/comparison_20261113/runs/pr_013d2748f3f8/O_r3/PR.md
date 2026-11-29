# Select Android Keystore when generating the settings key

Explicitly select the `AndroidKeyStore` provider when creating the settings encryption key, following [Android's keystore guidance](https://developer.android.com/privacy-and-security/keystore#use-the-android-keystore-provider). On Android 6, the default AES generator rejects the keystore parameters and initialization does not try another provider. Selecting the correct provider lets settings be saved when a new key is needed.

Validation: the provided `build_check` passed with `assembleDebug`, building both free and pro debug variants.
