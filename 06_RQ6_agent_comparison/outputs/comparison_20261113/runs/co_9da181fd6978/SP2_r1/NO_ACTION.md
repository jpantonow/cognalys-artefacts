Reason: an external contract prevents the correction: impact not confirmed

RVSec reported `MessageDigest.getInstance("MD5")` in the `MD5` class constructor (`app/src/main/java/org/cry/otp/MD5.java:19`). The call is real and uses the platform `MessageDigest`, so the report is accurate: the algorithm is MD5, not one of the SHA-2 algorithms RVSec expects.

The `MD5` class is used in only two places, and both implement the mOTP algorithm:

- `mOTP.gen` (`mOTP.java:20-24`) computes `md5(epoch + secret + PIN)` and shows its first 6 hex characters as the password. It first derives the 16-character secret as the first 16 hex characters of `md5(seed)`.
- `Profiles.java:250` shows that same derived secret in the "View Secret" dialog. The user then registers it on their mOTP server. The seed notes in `strings.xml:36` say this is the intended flow.

The class comment in `mOTP.java:14` points to the published algorithm at https://motp.sourceforge.net/. That page says the password is made "by hashing the following data with MD5" (time, PIN and the 16-hex-digit Init-Secret). It says the device shows "the first 6 digits of the MD5-hash". It says the server recomputes the value itself. It also states "MD5 is not a limitation". The password is therefore checked by a server that computes the same MD5. The displayed secret is a value the user copies to that server. If the client switched to SHA-256, the passwords would stop matching what any mOTP server computes, and the secrets users have already registered would stop matching too. A client-only change therefore cannot be made safely.

I found no use of MD5 elsewhere in the repository (a search for `MD5` and `MessageDigest` over `app/src` matched only these files). I could not check any server, so the server side rests on the mOTP page alone. The security impact of MD5 here is not established: the hash is part of a fixed external protocol that the app does not choose. I made no source changes and did not run the build.
