# Read the credential key directly from Android Keystore

Today `CryptoManager` reads a `KeyStore` entry to obtain the key used to encrypt and decrypt MQTT credentials and the OpenCelliD API key. RVSec reported the sequence of calls on that keystore. I changed the read to use `getKey` with the same alias, keeping key creation and the stored ciphertext format unchanged.

I made this change because of the RVSec report; I did not establish a security impact from the existing read. The CDR debug app builds. Please check existing encrypted credentials and first-time key creation on a device, and whether RVSec accepts the new sequence.
