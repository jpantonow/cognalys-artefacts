# No action

The checker flagged the use of MD5 in `app/src/main/java/org/cry/otp/MD5.java`. That class exists only to implement mOTP (`mOTP.java`, which links to the algorithm description at motp.sourceforge.net). The mOTP specification defines the one-time password as the first six hex characters of an MD5 digest, and the secret as the first 16 hex characters of the MD5 of the seed.

The app has to produce the same codes as the server or other mOTP clients, so switching to SHA-256 or another digest would give wrong codes and break every existing mOTP profile. A code change would be a regression, so I did not propose one.

An issue would not help either. The maintainers already chose MD5 on purpose, because the protocol requires it, and the weakness is in the mOTP scheme, not in this app's implementation. Nothing here is specific to this repository that they could act on.

I made no changes to the repository and did not run the build.
