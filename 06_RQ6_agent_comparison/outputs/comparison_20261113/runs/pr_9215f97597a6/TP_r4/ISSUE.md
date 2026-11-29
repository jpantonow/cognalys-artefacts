# RSA key sizes in SCEP enrollment

When requesting a certificate, `ScepClient.CertReq` passes the selected or managed key size to Java's `KeyPairGenerator` and uses the key to sign the request. RVSec reported an invalid RSA key size at this call without giving the size. The app offers 1024-bit keys, which are too short for signature generation under NIST guidance.

I didn't open a pull request because restricting all requests to the sizes checked by RVSec would also change the existing 8192-bit choice and managed configurations.

Would you prefer to remove the 1024-bit option while retaining the other existing sizes, even though RVSec may still report some of them? If the current behavior is intentional, please feel free to close this issue.

Otherwise I'm happy to work on a change that preserves the sizes you want to support.
