# Preserve Mobile-OTP compatibility

No maintainer report or code change is warranted for this finding. The digest is used only for mOTP: deriving the existing profile's 16-character hexadecimal secret, displaying that secret, and generating the six-character authentication code from the time, secret, and PIN.

The [Mobile-OTP algorithm documentation](https://motp.sourceforge.net/#how) specifies MD5 for code generation. Replacing it with SHA-256 or another digest would produce codes that existing servers cannot verify. Changing the seed derivation would also change existing profiles' shared secrets. This finding identifies a compatibility requirement, without demonstrating a defect that warrants changing the implementation.
