# Fall back to the default RSA key length when the managed config value is unsupported

## What this changes

For automatic enrollment, `CertInstaller` reads `rsa-key-length` from the managed configuration and passes it straight to `ScepClient.CertReq`, which hands it to `KeyPairGenerator.initialize`. The restriction is a free integer, so a value such as `0`, a negative number or `1000` makes key generation throw an `InvalidParameterException` ("invalid key size for algorithm RSA"). The worker catches it and only writes a line to the log, so auto enrollment and renewal silently never happen.

This change checks the value against the key lengths the app already offers (the `rsa_lens` array: 1024, 2048, 4096, 8192). If the value is not in that list, the worker logs a warning and uses `default_rsa_len` (4096) instead. The manual enrollment screen is unchanged, since its spinner only offers those values.

I did not change the list of offered sizes. 1024-bit keys are still selectable, which you may want to revisit separately.

## Why

A typo or unsupported value in the MDM configuration should not disable certificate enrollment without any visible sign. Falling back to the default keeps enrollment working and leaves a warning in the log.

## Testing

I ran the debug build (`assembleGoogleDebug`) and it passed. I did not run the app or test enrollment against a SCEP server, so the fallback path is untested at runtime.

## AI use

This contribution is AI-assisted.
