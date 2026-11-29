# Read the credential key directly from Android Keystore

I found that `CryptoManager` reads a KeyStore entry to obtain the key used to encrypt and decrypt MQTT credentials and the OpenCelliD API key. RVSec reported the sequence of KeyStore calls. I changed the lookup to `getKey` for the same alias, which Android documents as another way to retrieve the key. This change addresses the reported sequence; I have not established a security impact from the original lookup.

The CDR debug app builds. Please check credential creation and existing saved credentials on a device, and whether RVSec accepts the changed sequence.
