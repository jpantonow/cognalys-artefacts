# No action: SHA-1 in the signing certificate fingerprint

The runtime checker flagged `Helper.getFingerprint(Context)` for requesting a SHA-1 digest. I looked at the code and decided not to send a PR or an issue.

**What the code does.** `getFingerprint(context)` hashes the app's own signing certificate with SHA-1. It returns the hex string in the same form as the "SHA1" fingerprint shown by `keytool` and by app stores. `hasValidFingerprint` and `isSignedByFDroid` compare that string with the constants `fingerprint`, `fingerprint_fdroid` and `fingerprint_amazon` in `strings.xml`. `FragmentOptionsMisc` also shows it to the user. The overload that takes a hash name already exists, so callers can ask for another algorithm.

**Why this is not a security problem.**
- The digest is used to identify a certificate, not to authenticate data or protect a secret. Exploiting SHA-1 here would need a second preimage of a certificate, which is not feasible today. Known SHA-1 collision attacks do not apply.
- The check runs inside the app against constants that ship in the same APK. Anyone who can repackage the APK can change both the constants and the check. The hash algorithm therefore does not decide how much the check can be trusted.
- Moving to SHA-256 would mean replacing all three constants. I can't produce the F-Droid or Amazon SHA-256 values without those certificates. Guessing them would break the valid-fingerprint check and the F-Droid detection for release builds. Only the maintainers can do that safely, and the benefit is close to nothing.

**Conclusion.** The warning is accurate: the code does use SHA-1. In this context it is a deliberate use for matching a well-known fingerprint format, and it has no practical security impact. A code change would be risky and low value, and there is nothing for the maintainers to act on, so I'm not sending anything.
