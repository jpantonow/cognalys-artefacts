# No action

The runtime checker flagged `Helper.getFingerprint(Context)` for requesting a SHA-1 digest. I looked at how it is used and decided not to send a pull request or issue.

The digest is the SHA-1 of the app's own signing certificate. It is compared against three fixed strings in `strings.xml` (`fingerprint`, `fingerprint_fdroid`, `fingerprint_amazon`) to tell which distribution channel the install came from. It is also shown in the advanced settings screen so users can compare it with the SHA-1 line published in the README and with `keytool -printcert` output. It is not used to protect data, authenticate anyone, or verify a signature. Nothing relies on SHA-1 being collision resistant. The check is also easy to bypass in a modified build, so it was never a security boundary.

Moving to SHA-256 would not be a safe small change. The two non-default certificates (F-Droid and Amazon) have no SHA-256 value in the repository. The README lists SHA-256 only for the main certificate. I cannot derive the other two from the repository, and a wrong or missing value would make the valid-install check fail for those builds. That would change what users see: update prompts, the F-Droid detection and some feature gating. That decision, and the supply of the correct certificate values, belongs to the maintainers. A report would add little, because the maintainers already know which certificates they ship and can switch if they want to.

I made no code changes and did not run the build.
