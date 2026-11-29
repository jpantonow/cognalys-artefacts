# No action: signing-certificate fingerprint identification

The SHA-1 digest identifies the installed app's signing certificate, obtained from Android's package manager. It is displayed in settings and compared with three existing certificate fingerprints to recognize official and F-Droid builds for release classification and support/update behavior.

Impersonating an existing trusted certificate through this comparison would require a different certificate with the same fixed fingerprint, a second-preimage attack. SHA-1's known collision weakness does not establish that attack; [NIST distinguishes these properties](https://csrc.nist.gov/projects/hash-functions). This finding therefore does not demonstrate a practical vulnerability that warrants a report or patch. Changing only the digest algorithm would make the existing SHA-1 fingerprint comparisons fail and disrupt recognition of legitimate builds. No source changes are proposed.
