# Stop offering 1024-bit RSA keys for SCEP requests

In `ScepClient.CertReq` I generate the RSA key pair with `KeyPairGenerator.initialize(isKeyLen)`. That key signs the self-signed certificate and the CSR. The size comes from the key size spinner (1024, 2048, 4096, 8192), a saved setting, or the `rsa-key-length` MDM value, and nothing checks it. RVSec reported an invalid RSA key size at this call. It didn't tell me which value it saw.

This change drops 1024 from the spinner list and makes `CertReq` use at least 2048 bits, so an old saved setting or an MDM value of 1024 no longer produces a 1024-bit key. Those users get 2048-bit keys instead, and a saved 1024 selection falls back to the first list entry.

The project builds with this change (build_check passed). I haven't tested it on a device or against a SCEP server.

Open points: 2048 and 8192 stay selectable and RVSec may still report them, since it expects 3072 or 4096. Whether to also drop 2048, or add 3072, is your call. I couldn't read NIST SP 800-131A's key-size table, so the 1024 reasoning rests on general guidance toward larger keys.
