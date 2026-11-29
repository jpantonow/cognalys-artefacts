# No action

MD5 is used to derive and display the secret and generate codes for Mobile-OTP profiles. The [Mobile-OTP algorithm](https://motp.sourceforge.net/) specifies MD5 for code generation; replacing it with SHA-256 would produce different secrets and codes and break compatibility with existing profiles and servers. The finding alone does not justify changing the protocol or reporting a separate defect.
