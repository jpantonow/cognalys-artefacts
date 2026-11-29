# Use a fresh key generator for each vault retry

The vault uses `KeyGenerator` to create the Android Keystore key that encrypts stored secrets and the database passphrase. RVSec reported an unexpected call sequence when the generator is reused across fallback attempts. I create a fresh generator for each attempt so a retry does not initialize the same generator again. This change addresses the reported call sequence; I have not established a security impact from the existing sequence.

The vault still retrieves an existing key from Android Keystore and keeps the same ciphertext format. RVSec also reported that it could not find a generator for the key passed to `Cipher.init`; the existing-key path remains unchanged, so that report may persist.

The app builds with `assembleDebug`. Please check the fallback tiers on devices and whether RVSec accepts the revised sequence.
