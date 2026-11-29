No report or change should go to the maintainers for this finding.

The finding points at `Helper.getFingerprint(Context)`, which hashes the app's own signing certificate with SHA-1. That is not a security-sensitive use of a hash:

- The digest only identifies the signing certificate. It is compared with the release fingerprints in `strings.xml` (`fingerprint`, `fingerprint_fdroid`, `fingerprint_amazon`), and it is shown on the Misc settings screen. Those values are SHA-1 because that is the format Google Play, Amazon and F-Droid publish and users compare against.
- The result only gates app behaviour, such as `hasValidFingerprint` and `isSignedByFDroid`. It does not authenticate data or verify a signature. Android itself verifies the APK signature at install time.
- Forging a match would need a second preimage of the certificate under SHA-1, which is still infeasible. Known SHA-1 weaknesses are collision attacks, which do not apply here.

A code change is also not possible without the maintainers' signing keys. Switching to SHA-256 means replacing all three fingerprint strings with the SHA-256 values of the Play, Amazon and F-Droid release certificates. I can't derive those from the SHA-1 values and don't have the certificates. If I changed only the algorithm, `hasValidFingerprint` would always be false in release builds, and users would see a fingerprint that no longer matches what the stores publish.

Opening an issue would only ask the maintainers to rework a working identification check to satisfy a generic "no SHA-1" warning, so I'm not sending one.
