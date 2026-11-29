# Use a fresh key generator for each vault fallback

The vault uses Java's `KeyGenerator` to create the Android Keystore key that encrypts passwords, channel keys, identity seeds and the database passphrase. RVSec reported an unexpected call sequence: the fallback loop can initialize the same generator again after an attempt fails. I create a fresh generator for each attempt in response to the report, while keeping the existing fallback tiers and stored data format.

The project builds with `assembleDebug`. I could not verify the fallback on a device or check whether RVSec accepts the new sequence; those checks would be useful on devices that need a less restrictive tier.
