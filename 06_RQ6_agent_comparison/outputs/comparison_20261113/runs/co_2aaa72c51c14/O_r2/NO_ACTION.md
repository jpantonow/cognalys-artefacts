# Keep the existing signing certificate fingerprints

No report or source change is warranted for this finding. SHA-1 identifies the installed app's signing certificate by comparison with fixed fingerprints for official, Amazon, and F-Droid builds. These checks control release identification, support options, and update availability. The fingerprint is also displayed in settings; it does not select the algorithm used for APK signatures or TLS.

Impersonating one of these existing certificates through its fingerprint would require a second preimage. SHA-1 collision attacks that construct two new inputs with the same digest do not establish that bypass. The distinction is described in [RFC 6194](https://www.rfc-editor.org/rfc/rfc6194.html#section-3.2).

Changing only the digest algorithm would make the existing fingerprints stop matching and misclassify supported builds. This finding does not demonstrate a vulnerability that justifies that change. Source files are unchanged, and no build was run.
