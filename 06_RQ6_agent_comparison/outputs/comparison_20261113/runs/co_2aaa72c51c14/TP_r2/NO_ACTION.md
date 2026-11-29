Reason: confirmed violation without a safe correction: impact not confirmed

`Helper.getFingerprint` hashes the app's signing certificate with SHA-1. The result is compared with three bundled certificate fingerprints to classify the release and is also displayed in the debug settings (`app/src/main/java/eu/faircode/email/Helper.java:3297`, `app/src/main/java/eu/faircode/email/FragmentOptionsMisc.java:2722`). I did not establish a security impact from this use.

Replacing the algorithm alone would make those comparisons fail. The README supplies a SHA-256 fingerprint for one signing certificate, but I could not find the corresponding certificate material for the other two fingerprints in the repository (`README.md:149`, `app/src/main/res/values/strings.xml:3047`). Those values are needed to preserve the existing classifications. No source changes or build were made.
