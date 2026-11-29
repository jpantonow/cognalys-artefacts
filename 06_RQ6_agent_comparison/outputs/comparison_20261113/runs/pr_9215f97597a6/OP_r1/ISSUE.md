# 1024-bit RSA enrollment keys in ScepClient.CertReq

I traced RVSec's invalid RSA key-size report to `KeyPairGenerator.initialize(isKeyLen)` in `ScepClient.CertReq`; its [published check](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) accepts 3072 or 4096 bits. The default is 4096, but the selector and MDM policy can request 1024-bit keys, which sign enrollment requests and are installed or exported. [NIST guidance](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-131ar2.pdf) disallows 1024-bit RSA for new signatures.

I didn't open a pull request because enforcing those two sizes would also reject the existing 8192-bit choice, which that guidance permits. The report doesn't identify the measured size.

Is 1024-bit enrollment support intentionally retained for compatibility? This issue can simply be closed if the current behavior is intentional. Otherwise I'm happy to remove that option and validate MDM sizes while retaining larger keys.
