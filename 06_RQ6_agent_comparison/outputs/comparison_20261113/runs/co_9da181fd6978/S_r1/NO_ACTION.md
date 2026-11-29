# No action: MD5 use is required by the mOTP algorithm

The report flags the `MessageDigest.getInstance("MD5")` call in `app/src/main/java/org/cry/otp/MD5.java`. It wants a SHA-2 digest instead.

The helper has only two callers, and both implement the mOTP algorithm (see `mOTP.java`, which links to the spec at motp.sourceforge.net):

- `mOTP.gen` hashes the seed to get the secret. It then hashes `epoch + secret + PIN` and takes the first 6 hex characters as the one-time password.
- `Profiles` uses the same hash to show the user the derived mOTP secret.

mOTP is defined in terms of MD5. The app has to produce the same codes as the server and as other mOTP clients, which all use MD5. If we replaced MD5 with SHA-256 here, the app would generate codes that no mOTP server accepts, and the secrets shown to users would no longer match their servers. Every existing mOTP profile would stop working.

The app does not use MD5 for anything else. The HOTP and TOTP code paths do not call this helper.

A code change would therefore break the feature, and the use of MD5 here is a protocol requirement, not a mistake in how the API is used. Neither a pull request nor an issue is useful, so I am not sending anything to the maintainers.
