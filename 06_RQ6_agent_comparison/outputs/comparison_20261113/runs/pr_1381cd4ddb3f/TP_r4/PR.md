# Read Android keystore secret keys directly

Today `SecretService.getAndroidSecretKey` reads a `KeyStore` entry to obtain keys used to encrypt and decrypt the salt, master key and stored master password. RVSec reported the sequence of calls used for that read. I changed it to retrieve the secret key directly with `getKey`, keeping the same alias and key creation fallback. I made this change for the RVSec report; Android documents both ways of retrieving the key.

The app builds. I haven't checked this on a device or rerun RVSec; please verify first use and existing vault data, including biometric password storage and export/import paths.
