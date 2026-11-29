# No action: MD5 is required for Mobile-OTP compatibility

The reported digest is used only for Mobile-OTP: deriving the shared secret from the profile seed and generating the six-character password from the time, secret and PIN. The profile's secret display uses the same derivation.

The [Mobile-OTP protocol documentation](https://motp.sourceforge.net/#intro) specifies MD5 for password generation. Replacing it with SHA-256 would produce different passwords that existing servers would reject; changing the seed derivation would also change existing profiles' shared secrets. This finding does not establish a separate implementation vulnerability that warrants a patch or issue.

No source changes were made, and no build was run.
