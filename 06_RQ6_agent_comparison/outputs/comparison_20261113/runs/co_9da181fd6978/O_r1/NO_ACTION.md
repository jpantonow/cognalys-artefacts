# Preserve mOTP compatibility

The reported MD5 use supports mOTP: it derives the profile's 16-character secret from its seed and generates six-character one-time passwords from the time, secret and PIN. The same derivation supplies the secret displayed for server enrollment.

The [Mobile-OTP protocol documentation](https://motp.sourceforge.net/#how) specifies MD5 for generating these passwords. Replacing it with SHA-256 or another hash would change the enrolled secrets and login codes, breaking authentication with existing servers. This report does not establish an implementation defect that warrants a patch or issue. No source changes are proposed.
