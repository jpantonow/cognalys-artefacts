# No action: SHA-1 signing-certificate fingerprint in Helper.getFingerprint

The runtime report flags `Helper.getFingerprint(Context)` because it hashes the app's signing certificate with SHA-1. I looked at how it is used and decided not to send a pull request or an issue.

What the code does: it computes the SHA-1 of the installed app's signing certificate. It compares the result with the fingerprints in `strings.xml` (`fingerprint`, `fingerprint_fdroid`, `fingerprint_amazon`) to tell which store build is running. It also shows the value on the Misc settings screen. The hash is never used to verify a signature, authenticate data or protect a secret. The input is the public certificate, so the weakness of SHA-1 (collisions) gives an attacker nothing here. Anyone able to repackage the app could just edit the comparison.

Why not a code change: moving to SHA-256 needs the SHA-256 value of each of the three signing certificates. The README publishes one for the main release key. The F-Droid and Amazon keys have no published SHA-256 that I could check, and I do not have those certificates. Guessing the values would make `hasValidFingerprint` and `isSignedByFDroid` return false for real builds. Only the maintainers can produce the right values. The SHA-1 string is also what users see in settings and compare with the README, so changing it would alter visible behaviour.

Why not an issue: the finding is a low-risk false positive for this use, and the fix depends on key material only the maintainers hold. They are unlikely to get much from a report of this kind.

I did not run the build, because I made no code changes.
