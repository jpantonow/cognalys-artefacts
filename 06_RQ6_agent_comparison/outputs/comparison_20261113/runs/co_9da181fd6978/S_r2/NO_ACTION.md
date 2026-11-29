# No action

The checker flagged the MD5 digest used by the app's mOTP profile type. I don't think this should go to the maintainers, either as a patch or as an issue.

The MD5 helper is used in only two places: `mOTP.gen` and the mOTP secret derivation in `Profiles.java`. The mOTP scheme (https://motp.sourceforge.net/, linked in the code) is defined as the first 6 hex characters of `MD5(epoch + secret + PIN)`, where the secret is the first 16 hex characters of `MD5(seed)`. Existing mOTP tokens and servers all compute this exact value.

Replacing MD5 with SHA-256 or another digest would produce different codes. They would no longer match any mOTP server or other mOTP client, so the feature would stop working for every user. Offering both digests would not help either, because the server decides which one is valid.

The digest is not used for password storage, signatures or integrity checks. It is used only to generate a one-time code in a protocol that fixes MD5. The warning is therefore expected for an interoperable mOTP implementation, and the maintainers already link the specification in `mOTP.java`.

I made no code changes. If the maintainers want to silence this kind of warning, they can add a short comment saying MD5 is required by the mOTP specification. That is a documentation choice for them, and it doesn't need an outside report.
