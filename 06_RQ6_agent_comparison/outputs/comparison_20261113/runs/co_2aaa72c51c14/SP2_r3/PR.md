# Use SHA-256 for the app signing certificate fingerprint

`Helper.getFingerprint` hashes the app's signing certificate with `MessageDigest.getInstance("SHA1")`. The result is shown in the advanced settings and compared in `hasValidFingerprint` and `isSignedByFDroid` with the values in `strings.xml`. RVSec reported this call as using SHA-1, which is not one of the SHA-256, SHA-384 or SHA-512 names it expects.

The default is now `SHA-256`. I replaced the stored comparison values with SHA-256 digests of the same certificates. The release one is the SHA256 line in the README. The F-Droid one is the signer digest on F-Droid's verification page for the FairEmail build. Both sides are computed inside the app, so nothing stored or sent depends on the old value. Users will see a 64-character fingerprint in the settings.

Open point: I could not find a SHA-256 for the Amazon certificate, so I removed `fingerprint_amazon` and its entry in `hasValidFingerprint`. An Amazon-signed install would no longer count as validly signed. Please supply that digest if such installs matter, or tell me to keep the entry another way.

The project builds (`build_check` passed). I did not run tests or try it on a device. AI-assisted.
