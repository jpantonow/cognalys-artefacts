Reason: confirmed violation without a safe correction: impact not confirmed

`Helper.getFingerprint` hashes the installed app's signing certificate with SHA-1. Its result is compared with three fingerprints in `app/src/main/res/values/strings.xml` to classify the signing certificate, and it is also displayed in the app. The repository documents the SHA-256 fingerprint for one of those certificates in `README.md`, but I could not find the corresponding certificates or SHA-256 fingerprints for the other two.

Changing the algorithm without updating all three comparisons would change which builds the app recognizes. I could not establish a security impact from the examined uses, and I cannot preserve the known classifications with the information found. No source change is proposed.
