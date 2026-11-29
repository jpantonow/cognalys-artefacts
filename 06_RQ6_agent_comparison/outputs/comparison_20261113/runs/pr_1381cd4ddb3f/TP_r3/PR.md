# Read Android keystore secret keys with getKey

`SecretService` currently loads a Java `KeyStore` entry to obtain the Android key used to encrypt and decrypt values including the stored salt, master password and master key. RVSec reported the sequence of calls on that store. I changed the read to `getKey`, retaining the existing key-generation fallback when no secret key is found.

I made this change because of the RVSec report; Android documents the existing entry-based read, and I have not established a security impact from its call order. The app builds with `assembleDebug`. Please check first use and existing vault data on Android devices, and whether RVSec accepts the new sequence; I have not verified all export and import consumers or device providers.
