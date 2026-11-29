# Stop offering 1024-bit RSA keys for SCEP requests

`ScepClient.CertReq` creates the enrollment key with `KeyPairGenerator.getInstance("RSA")` and passes the key size straight to `initialize`. The size comes from the key-size spinner (1024, 2048, 4096, 8192) or from the `rsa-key-length` MDM setting. RVSec reported an invalid RSA key size at this call.

NIST SP 800-131A Rev. 2 lists 1024-bit RSA as disallowed, so I removed 1024 from the spinner and made `CertReq` raise any smaller size (for example from MDM) to 2048. A stored 1024 setting now falls back to 2048 in the spinner. The app builds (`assembleGoogleDebug` passed); I added no tests, as the module has none.

I left 2048 and 8192 as they were, because I found nothing showing they are weak, and lowering 8192 would reduce strength. RVSec may still report those sizes, and I couldn't tell which size it saw. Whether to also restrict choices to 3072 and 4096 is the maintainers' call. I didn't check how SCEP servers react to the change.

AI assistance was used for this contribution.
