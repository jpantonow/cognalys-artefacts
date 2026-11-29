# Review RSA key sizes for SCEP enrollment

I found that ScepClient uses Java's KeyPairGenerator with the selected or managed RSA key length to sign the certificate request. RVSec reported an invalid RSA key size at this call, though its message did not identify the size it observed. The app offers 1024 bits, which NIST guidance disallows for generating signatures; 2048 and 8192 bits are also selectable.

I didn't open a pull request because restricting sizes to 3072 or 4096 bits would silently change the 2048- and 8192-bit choices as well as managed configurations.

Would you like to remove the 1024-bit choice and set a minimum for managed enrollment, or is that size intentionally supported? If the current behavior is intentional, please feel free to close this issue.

Otherwise I'm happy to prepare a change that preserves the intended key-size options.
