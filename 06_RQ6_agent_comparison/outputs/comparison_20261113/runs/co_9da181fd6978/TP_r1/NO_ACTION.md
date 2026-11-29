Reason: an external contract prevents the correction: impact not confirmed

The Mobile-OTP protocol specifies MD5 when generating the one-time password ([How it's done](https://motp.sourceforge.net/)). The app computes that password in `app/src/main/java/org/cry/otp/mOTP.java` and displays and copies it in `Home.java`. Changing that digest would produce passwords incompatible with Mobile-OTP servers.

The same helper also derives the displayed secret from the saved seed. Changing that derivation would change the secret for existing profiles, even though the protocol does not prescribe this app's seed derivation. The security impact of this use of MD5 in the app has not been established.
