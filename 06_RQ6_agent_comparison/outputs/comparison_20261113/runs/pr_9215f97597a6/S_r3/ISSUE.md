# RSA key length: 1024 is offered, and the managed "rsa-key-length" value is not validated

A runtime check of the app flagged the RSA key generation in `ScepClient.CertReq` with "invalid key size for algorithm RSA". I could not tell from the report which size was used, so this is based on reading the code. I have not changed anything.

The key length reaches `keyGen.initialize(isKeyLen)` in `ScepClient.CertReq` from two places:

1. The "Key Size" spinner in `ScepFragment`. Its entries (`rsa_lens` in `strings.xml`) are 1024, 2048, 4096 and 8192. The default is 4096.
2. The managed configuration key `rsa-key-length` (an integer), read in `CertInstaller` for auto-enroll. It is passed on as-is. `ScepFragment` only checks that the value is greater than 0.

Two things follow from this:

- 1024-bit RSA is below what current guidance considers acceptable (2048 is the usual minimum), and it is one tap away in the UI.
- An MDM admin can set `rsa-key-length` to any integer, such as 0, a negative number, or a value the provider rejects. `KeyPairGenerator.initialize` then throws an unchecked `InvalidParameterException`. `CertInstaller.requestScep` doesn't catch it, so the scheduled enrollment work would likely fail with a crash instead of a logged error. I haven't run this case.

I didn't send a patch because the right fix depends on how you want to handle compatibility. Some SCEP servers may still need 1024-bit keys, and removing that option would be a product decision.

Possible options:

- Remove 1024 from `rsa_lens`, or keep it but label it as insecure.
- In `CertInstaller` and `ScepFragment`, check the managed value against the allowed sizes. If it isn't one of them, log a warning and use `default_rsa_len`.
- Catch the invalid-size case in `requestScep` so a bad value is logged instead of crashing the worker.

I can turn any of these into a PR if you tell me which you prefer.
