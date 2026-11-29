# RSA key size choices in SCEP enrollment

I found that SCEP enrollment passes the selected key size to Java's KeyPairGenerator, and the app offers 1024, 2048, 4096 and 8192 bits. RVSec reported an invalid RSA key size at that call but did not include the value it observed. NIST guidance disallows 1024-bit RSA keys for generating signatures, which the enrollment request uses.

I didn't open a pull request because restricting the generator to 3072 or 4096 bits would also change the existing 2048- and 8192-bit choices, while changing only 1024 bits might not address the value RVSec observed.

Should the 1024-bit option be retired while preserving the larger choices? If the current behavior is intentional, this issue can simply be closed. Otherwise I'm happy to work on a change that preserves the intended key-size choices.
