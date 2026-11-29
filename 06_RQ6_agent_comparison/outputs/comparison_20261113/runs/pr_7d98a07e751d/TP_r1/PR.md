# Create a fresh key generator for each vault attempt

The vault uses a Java KeyGenerator to create the Android Keystore key that encrypts locally stored secrets and the database passphrase. RVSec reported an unexpected call sequence: the fallback loop can initialise the same generator again after an attempt fails. I create a fresh generator for each attempt in response to that report, keeping the existing key alias and fallback tiers.

The app builds with assembleDebug; I did not run tests. Please check the fallback on affected devices, existing stored data, and whether RVSec accepts the new sequence.
