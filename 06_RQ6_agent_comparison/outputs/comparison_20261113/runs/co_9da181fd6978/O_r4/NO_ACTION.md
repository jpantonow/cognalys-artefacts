# Preserve mOTP compatibility

No change or issue is warranted for this finding. The [Mobile-OTP algorithm](https://motp.sourceforge.net/#how) specifies MD5 over the time, shared secret and PIN, with the first six hexadecimal characters used as the one-time password. Replacing MD5 with SHA-256 would produce codes that existing mOTP servers cannot verify.

The app also derives the shared secret from the seed using MD5 and displays that same secret for server setup. Changing that derivation would invalidate existing enrollments. These uses support mOTP compatibility; the reported algorithm choice alone does not establish an implementation defect. No source changes were made, and no build was run.
