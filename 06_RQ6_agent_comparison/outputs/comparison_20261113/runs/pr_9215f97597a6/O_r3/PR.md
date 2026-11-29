# Require at least 2048-bit RSA keys for new enrollments

Remove the 1024-bit option from the key-size selector and reject RSA sizes below 2048 bits before starting enrollment. This prevents manual and managed enrollment from generating keys below the minimum recommended for RSA signatures in [NIST SP 800-131A](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf).

Managed deployments configured with smaller keys must update `rsa-key-length` to at least 2048 bits.

A temporary JVM harness verified that undersized values are rejected and that 2048, 4096, and 8192 pass size validation. The selector values were also checked. The Google debug build passed using `build_check` with `ANDROID_USER_HOME` set to a writable temporary directory. Enrollment against a SCEP server was not tested.
