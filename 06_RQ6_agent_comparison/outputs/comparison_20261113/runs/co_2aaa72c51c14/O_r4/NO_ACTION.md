# No action needed for the signing-certificate fingerprint

The SHA-1 digest identifies the installed app's signing certificate. It is displayed in advanced settings and compared with fixed certificate fingerprints in `app/src/main/res/values/strings.xml` to recognize official, Amazon, and F-Droid builds. This call does not hash email content or validate TLS certificates.

Impersonating one of these existing certificates would require a different certificate with the same fixed fingerprint, a second-preimage attack. SHA-1's collision weakness does not establish that capability; [NIST distinguishes these security properties](https://csrc.nist.gov/projects/hash-functions). The reported algorithm use alone therefore does not demonstrate a vulnerability in this context.

Changing the digest alone to SHA-256 would make the existing SHA-1 comparisons fail, disrupting release recognition and update checks. A migration would require verified SHA-256 fingerprints for all supported signers. No source change or maintainer report is warranted by this finding. No build was run.
