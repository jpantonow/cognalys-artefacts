# Use Android Keystore explicitly for settings key generation

Select the Android Keystore provider when generating the AES key for encrypted settings. On Android 6.0, the default AES generator rejects the Keystore-specific parameters, so creating the settings key can fail. This follows the [documented key generation approach](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec) and preserves the existing key alias and encrypted settings format.

The project builds: the requested build check passed with `assembleDebug`. Android device tests were not run.
