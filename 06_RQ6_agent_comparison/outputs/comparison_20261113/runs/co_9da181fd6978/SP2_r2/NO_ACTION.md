Reason: an external contract prevents the correction: impact not confirmed

The reported call is `MessageDigest.getInstance("MD5")` in the `MD5` class (`app/src/main/java/org/cry/otp/MD5.java`, line 19). The RVSec report is correct as far as the code goes: the algorithm is MD5, which is not in the list RVSec expects.

The class has two callers, and both implement the mOTP scheme:

- `mOTP.gen` (`mOTP.java`, lines 20–24) hashes the current time, a secret and the user's PIN with MD5 and shows the first 6 hex characters as the one-time password.
- `Profiles.java` (line 250) shows the same MD5-derived secret to the user.

`mOTP.java` links to the mOTP description (`motp.sourceforge.net`), and the app's info string names "mOTP - http://motp.sf.net" as a reference (`res/values/strings.xml`, line 19). That page says mOTP passwords are produced "by hashing the following data with MD5" and that the first 6 digits of the MD5 hash are the password. The password is checked by a server (or other mOTP verifier) that the user runs. That verifier computes MD5 itself, so a client that used SHA-256 would show codes no mOTP server accepts. The same applies to the secret that the app derives from the seed with MD5: it has to match what the verifier holds.

So the algorithm is fixed by the protocol the app implements, not chosen by the app, and the client cannot change it alone. The spec page does not describe the exact concatenation order, so I relied on it only for the choice of MD5. I did not find a security impact that is specific to this app: the hash is computed over a secret, a PIN and a time value as the protocol defines. The HOTP and TOTP code paths do not use this class.

No code was changed and nothing should be sent to the maintainers. A SHA-256 variant would be a new, incompatible protocol, and the maintainers would have to decide that, not an outside contributor.
