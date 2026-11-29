Reason: violation without security impact

The Mobile-OTP specification's “How it's done” section requires MD5 to generate the one-time password: https://motp.sourceforge.net/. The app uses that calculation in `app/src/main/java/org/cry/otp/mOTP.java` and displays or copies the result in `app/src/main/java/org/cry/otp/Home.java`. Replacing the hash would change the protocol's one-time passwords.

The same digest also derives the secret displayed for enrollment from the saved seed (`app/src/main/java/org/cry/otp/Profiles.java`). Changing that derivation would change the secret for existing profiles. The report alone does not establish a security impact in this use, and a client-only substitution cannot preserve the existing protocol and enrolled secrets.
