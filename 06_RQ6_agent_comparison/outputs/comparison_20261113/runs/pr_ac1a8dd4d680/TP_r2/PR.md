# Read the credential key directly from Android Keystore

Today `CryptoManager` reads a `KeyStore` entry to obtain the key used to encrypt MQTT credentials and the OpenCelliD API key. RVSec reported the sequence ending with that entry read. I changed it to read the secret key directly from the same alias; this addresses the reported sequence without changing the key or the stored ciphertext format. The existing read is not known to weaken the protection of these credentials.

The CDR debug app build passes. Please check key creation and credentials saved by an earlier version on a device, and confirm that RVSec accepts the new sequence.
