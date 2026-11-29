# No action: MD5 use is required by the mOTP algorithm

The runtime checker flagged the `MD5` helper because it calls `MessageDigest.getInstance("MD5")` and the checker expects a SHA-2 family digest.

That helper is used only by `mOTP.gen` and by the mOTP profile setup in `Profiles.java`. The mOTP scheme (https://motp.sourceforge.net/, linked from `mOTP.java`) is defined as the first 6 hex characters of `MD5(epoch + MD5(seed)[0:16] + PIN)`. Tokens and servers that implement mOTP all compute exactly this. Replacing MD5 with SHA-256 would produce codes that never match the ones from other mOTP clients or from the server, so the mOTP feature would stop working for every existing profile.

MD5 here is a fixed part of a third-party protocol. The app is not choosing it as a general-purpose hash for passwords, signatures or integrity checks. The HOTP and TOTP code paths do not use MD5.

Making the digest configurable or switching it would break interoperability without a security gain that the user could use. A pull request would be wrong, and an issue would only ask the maintainers to act on something they have already chosen on purpose. Nothing should be sent.
