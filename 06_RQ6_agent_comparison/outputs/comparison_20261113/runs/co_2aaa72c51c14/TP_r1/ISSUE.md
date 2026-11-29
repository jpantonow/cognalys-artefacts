# SHA-1 signing fingerprints in Helper.getFingerprint

I found that `Helper.getFingerprint` uses `MessageDigest` with SHA-1 to hash the installed app's signing certificate. RVSec reported that call; Android recommends SHA-256, and the computed value is compared with fingerprints used to identify releases as well as displayed in settings.

I didn't open a pull request because replacing the algorithm alone would stop the existing signer comparisons from matching. The README provides the SHA-256 fingerprint for the official signing certificate, but I couldn't verify equivalent values for the Amazon and F-Droid certificates from the project.

Could you provide the SHA-256 fingerprints for those two certificates, or simply close this issue if the current behaviour is intentional? Otherwise I'm happy to update the comparisons and check the release classification.
