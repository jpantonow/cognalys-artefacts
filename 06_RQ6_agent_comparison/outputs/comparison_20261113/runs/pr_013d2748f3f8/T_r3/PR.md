# Select Android Keystore for settings key generation

Select the Android Keystore provider explicitly when generating the settings encryption key. This ensures the generator accepts the keystore-specific parameters and creates the key in the same keystore used to retrieve it later.

The debug build passed with `build_check`.
