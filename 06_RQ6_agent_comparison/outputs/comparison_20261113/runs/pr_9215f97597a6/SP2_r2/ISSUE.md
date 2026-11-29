# Key size choices in ScepClient.CertReq beyond 3072/4096

`ScepClient.CertReq` calls `KeyPairGenerator.getInstance("RSA")` and `keyGen.initialize(isKeyLen)`. The size comes from the key size spinner (1024, 2048, 4096, 8192; default 4096) or from the MDM `rsa-key-length` setting, which takes any integer. RVSec flagged this call as an invalid RSA key size without saying which value it saw. It expects 3072 or 4096.

I didn't open a pull request because every change that satisfies it removes 2048 or 8192, which aren't weak, and users or their MDM may rely on them. I also can't tell what sizes your SCEP servers expect.

Is the current list intentional, or would you prefer only 3072 and 4096, or just dropping 1024? You can simply close this if the current behaviour is intended. Otherwise I'm happy to send a pull request for the list you choose, including how saved and MDM values are mapped.
