# Read credential encryption keys directly from the keystore

`CryptoManager` uses a Java `KeyStore` entry to retrieve the key for encrypting and decrypting MQTT credentials and the OpenCelliD API key. RVSec reported the sequence of calls used to read that entry. I changed the lookup to read the secret key directly with `getKey`, using the same alias and keeping key creation when no secret key is found. This change addresses the reported call sequence; I found no security impact from the previous read order.

The CDR debug app builds. Please check a fresh install and credentials saved by an earlier version on a device, and verify whether RVSec accepts the changed sequence.
