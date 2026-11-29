# Require RSA keys of at least 2048 bits for enrollment

Remove the 1024-bit RSA option and reject enrollment key lengths below 2048 bits before generating a key. This also covers lengths supplied by managed configuration and follows [NIST's minimum for RSA signature generation](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf).

Document the minimum in the managed configuration description. Administrators using shorter keys must update their configuration before requesting new certificates.

The Google debug app builds successfully using `/home/antonow/comparison_20261113/bin/build_check` with `ANDROID_USER_HOME` set to a writable temporary directory. A temporary JVM check confirmed that negative, zero, 1024-bit and 2047-bit lengths are rejected, while 2048, 3072, 4096 and 8192 pass key-length validation. Certificate enrollment against a server was not tested.
