Reason: an external contract prevents the correction: impact not confirmed

RVSec reported the MD5 selection in `app/src/main/java/org/cry/otp/MD5.java`. The [Mobile-OTP specification, “How it's done”](https://motp.sourceforge.net/) specifies MD5 for the one-time password that a server verifies. `app/src/main/java/org/cry/otp/mOTP.java` uses this calculation for the displayed code, so changing it on the phone alone would change the protocol.

The same class also derives the secret displayed by `app/src/main/java/org/cry/otp/Profiles.java` from the saved seed. That derivation is an app choice, but changing it would change the secret users have provisioned with their verifier. The reported algorithm violates RVSec's check, but a security impact of its use in this app has not been established. No source change is proposed.
