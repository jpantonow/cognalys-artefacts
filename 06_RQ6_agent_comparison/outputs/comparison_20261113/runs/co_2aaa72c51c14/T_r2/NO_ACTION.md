# No action

The SHA-1 digest identifies the installed app's signing certificate against fixed fingerprints for known distributions. It is used for release identification and related behavior, including update checks and third-party build notices.

Known SHA-1 collision attacks do not provide a practical way to match one of these existing certificate fingerprints. A modified build can also change its own checks, so this comparison is not a security boundary for an adversarial build. Changing the digest alone would break recognition of the existing distributions unless all corresponding fingerprints were replaced. The reported use does not warrant a maintainer report or source change.
