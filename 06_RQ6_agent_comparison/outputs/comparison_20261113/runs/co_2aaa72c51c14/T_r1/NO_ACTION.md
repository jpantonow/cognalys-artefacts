# No action

The SHA-1 fingerprint identifies the app's own signing certificate against fixed, existing fingerprints. It is used to identify distribution builds and control related app behavior, not to verify a certificate supplied by a remote peer.

Known SHA-1 collision attacks do not let an attacker substitute a certificate for one of these fixed fingerprints. An altered app could also alter its own check. Changing the digest alone would make the existing fingerprint comparisons fail, without addressing a demonstrated vulnerability.
