# No action

mOTP uses MD5 to generate its one-time passwords, as required by the [Mobile-OTP protocol](https://motp.sourceforge.net/). Replacing it with a different digest would produce codes that existing servers cannot verify. The use of MD5 here alone does not establish a practical attack on this application, so there is no specific issue to report or compatible change to propose.
