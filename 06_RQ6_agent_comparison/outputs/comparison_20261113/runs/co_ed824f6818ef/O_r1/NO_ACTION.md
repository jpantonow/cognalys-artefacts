# No action on the reported key and IV initialization

The reports do not establish an invalid, hardcoded, or zero key or IV. The private-key encryption path supplies an eight-byte salt buffer and 1,000 hashing iterations. Encryption fills the salt using a cryptographic random generator, then hashes the user-provided password with that salt. The resulting SHA-256 digest is split into a 16-byte AES key and a 16-byte CBC IV before either is used.

The zero-filled allocations are temporary buffers populated from the digest. Clearing those buffers after cipher initialization does not clear the parameter objects: both constructors copy their input bytes, as documented in the Android references for [key parameters](https://developer.android.com/reference/javax/crypto/spec/SecretKeySpec) and [IV parameters](https://developer.android.com/reference/javax/crypto/spec/IvParameterSpec). The salt is also copied into the stored encrypted data before its temporary buffer is cleared, allowing decryption to reproduce the same key and IV.

These findings do not justify changing the existing storage format or sending a defect report. This conclusion concerns the reported initialization calls, rather than the overall strength of the legacy password-based encryption format. No source files were changed and no build was run.
