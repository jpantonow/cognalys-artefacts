# Create a fresh key generator for each vault retry

Today `KeystoreSecretVault` uses a `KeyGenerator` to create the Android Keystore key that encrypts stored passwords, channel keys, identity seeds and the database passphrase. RVSec reported an unexpected call sequence on the generator. I create a fresh generator for each fallback attempt so a retry does not initialize the same instance again. I made this change because of the RVSec report; I have not established a security impact from the existing retry sequence.

The app builds with `assembleDebug`; I did not run tests. Please check the fallback on affected Android devices and whether RVSec accepts the new sequence, including when an existing Keystore key is loaded. Please also verify previously stored secrets on a device.
