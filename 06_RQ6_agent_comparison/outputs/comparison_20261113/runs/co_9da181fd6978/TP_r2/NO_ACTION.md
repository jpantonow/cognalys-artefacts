Reason: an external contract prevents the correction: impact not confirmed

The [Mobile-OTP algorithm, “How it's done”](https://motp.sourceforge.net/) specifies MD5 for the one-time password. The app performs that calculation in `app/src/main/java/org/cry/otp/mOTP.java`; changing it would produce passwords that do not follow the protocol.

The same digest also derives the secret shown to users for enrollment from a saved seed (`mOTP.java` and `app/src/main/java/org/cry/otp/Profiles.java`). Changing that derivation would change the secret for existing profiles. RVSec correctly reports the MD5 call in `app/src/main/java/org/cry/otp/MD5.java`, but a security impact from this particular use has not been established, and a client-only replacement would change values used outside the app.
