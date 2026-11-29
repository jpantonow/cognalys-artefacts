# RSA key sizes in SCEP enrollment

I found that SCEP enrollment uses `KeyPairGenerator` with the key size selected by the user or supplied through MDM. RVSec reported an invalid RSA key size at this call but did not specify the size. The available choices include 1024 bits, which is below the minimum in [NIST's guidance for RSA signature generation](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-131ar2.pdf); the generated key signs the request and its self-signed certificate.

I didn't open a pull request because restricting sizes to 3072 and 4096 would also change the existing 2048- and 8192-bit choices, and I don't know which size RVSec observed.

Would you prefer to remove the 1024-bit choice while retaining the larger choices? If the current behavior is intentional, this issue can simply be closed. Otherwise I'm happy to work on the agreed change.
