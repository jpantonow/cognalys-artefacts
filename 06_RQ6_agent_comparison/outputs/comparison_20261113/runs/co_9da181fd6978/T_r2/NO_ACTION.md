# No action

The app uses MD5 to derive the mOTP secret from the seed and to generate mOTP codes. The [Mobile-OTP specification](https://motp.sourceforge.net/#how) requires MD5 for code generation. Replacing it with SHA-2 would produce different codes that existing mOTP servers cannot verify, and changing the seed derivation would change existing secrets.

The finding alone does not establish a vulnerability that can be fixed without changing the protocol or breaking compatibility. No change or issue is warranted on that basis.
