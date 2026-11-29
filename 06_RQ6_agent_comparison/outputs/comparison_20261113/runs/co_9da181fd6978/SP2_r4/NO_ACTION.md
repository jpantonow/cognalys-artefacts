Reason: an external contract prevents the correction: impact not confirmed

RVSec saw `MessageDigest.getInstance("MD5")` in the `MD5` class (`app/src/main/java/org/cry/otp/MD5.java`, line 19). The call is on `java.security.MessageDigest` and the algorithm is a literal, so the report is real in the plain sense: MD5 is not in RVSec's list of expected algorithms. I am not calling it a false positive.

The class has no other use in the repository. I searched for `MD5` and `MessageDigest` across `app/src` and found three call sites. `mOTP.gen` (`mOTP.java`, lines 20 and 23) and the "show secret" dialog in `Profiles.java` (line 250) use it. Everything it hashes is part of the mOTP one-time-password scheme the app implements. `mOTP.java` links the scheme's description at https://motp.sourceforge.net/, and the app's info string lists "mOTP - http://motp.sf.net" as a reference.

That page says the one-time password is produced "by hashing the following data with MD5", then taking the first six characters. It says the server verifies the password because it knows the same time, secret and PIN. The page calls mOTP "a de facto standard" with more than 40 implementations. The page does not give a byte-level specification, so I could not check the exact concatenation order from it.

The server is a third party that the user operates or uses, and it computes MD5 over the same inputs. If the app switched to SHA-256, the six characters it shows would stop matching what the server expects, and every mOTP profile would fail to log in. Only an opt-in change that the mOTP servers also support could fix this, and nothing in this repository offers that. I did not invent such a setting.

I could not confirm a security impact. The code does not use MD5 for a choice the app made. Whether the secret derivation in `MD5(seed).substring(0, 16)` is required by the scheme or is this app's own step is not settled by the page. Even so, the derived secret feeds the same server-compared code. Changing it would also change the codes for every stored profile.

Searched: all of `app/src` (main and test), the build file and the string resources. There is no README or other design document. The only test (`app/src/test/java/TotpTests.java`) covers TOTP and does not touch `MD5`. I did not run the build because I made no change.
