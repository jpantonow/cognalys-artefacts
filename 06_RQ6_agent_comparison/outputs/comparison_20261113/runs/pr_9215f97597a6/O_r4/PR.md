# Require at least 2048-bit RSA keys for enrollment

Remove the 1024-bit option from the key-size selector and reject enrollment key sizes below 2048 bits with a clear error before generating a key. This also covers sizes supplied by managed enrollment policies. RSA keys below 2048 bits are unsuitable for new signatures under [NIST SP 800-131A](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-131ar2.pdf).

Validation: a local Java check confirmed that negative, zero, 1024-bit and 2047-bit sizes are rejected, while 2048, 4096 and 8192 pass size validation. The build check passed for `:app:assembleGoogleDebug` with `ANDROID_USER_HOME` set to a writable temporary directory. Enrollment against a SCEP server was not tested.
