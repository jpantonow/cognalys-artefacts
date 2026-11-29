# Read Android keystore secret keys directly

`SecretService.getAndroidSecretKey` loads a Java `KeyStore` entry and extracts the secret key used to encrypt and decrypt app data, including the stored master key and salt. RVSec reported the order of the keystore calls; I changed the lookup to use `getKey` directly with the same alias and retain key generation when no secret key is found. This change is solely in response to RVSec's report; I found no security impact from the existing read sequence.

The debug app build passed. I have not verified the lookup on a device or with existing vault data; please also check whether RVSec accepts the changed sequence.
