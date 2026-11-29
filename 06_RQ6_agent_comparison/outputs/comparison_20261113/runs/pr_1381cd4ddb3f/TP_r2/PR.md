# Read Android keystore secret keys with getKey

Today `SecretService.getAndroidSecretKey` uses `KeyStore.getEntry` to retrieve the key used to encrypt and decrypt values such as the stored salt and master password. RVSec reported the sequence of calls on that keystore. I changed the lookup to `getKey` with the same alias, keeping the existing key-generation fallback.

I made this change because of the RVSec report; I have not established a security impact from the existing lookup. The debug app builds. Please check retrieval of existing keys and first-time key creation on a device, including access to data saved by an older version, and whether RVSec accepts the new sequence.
