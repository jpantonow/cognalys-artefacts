# No action

Mobile-OTP specifies MD5 for generating one-time passwords. The app uses it to derive the profile secret and generate codes; changing the digest would change those values and prevent existing Mobile-OTP servers from accepting the codes. The reported use does not by itself justify a change or an issue.

Reference: [Mobile-OTP algorithm](https://motp.sourceforge.net/#how)
