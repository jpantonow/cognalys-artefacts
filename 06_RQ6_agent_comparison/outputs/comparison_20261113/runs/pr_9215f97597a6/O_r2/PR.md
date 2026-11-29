# Require at least 2048-bit RSA for certificate enrollment

Remove the 1024-bit option from the key-size selector and reject sizes below 2048 bits before starting a certificate request, including requests from managed configuration. This prevents new enrollments from generating RSA keys below the [minimum recommended for signature generation](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-131ar2.pdf).

Checked that undersized values are rejected, sizes of 2048 bits and above pass validation, and the selector retains 2048, 4096 and 8192 bits with a 4096-bit default. The Google debug build passed using the provided build check with a temporary writable Android settings directory for the debug signing key.
