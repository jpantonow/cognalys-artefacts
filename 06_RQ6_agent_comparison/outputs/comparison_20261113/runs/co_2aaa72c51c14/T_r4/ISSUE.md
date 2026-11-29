# Use SHA-256 for app signing certificate fingerprints

The app identifies its signing certificate using SHA-1 fingerprints. These comparisons affect how the app recognizes official and F-Droid builds and enable some behavior based on that identity. SHA-1 has known collision weaknesses, so SHA-256 would provide a stronger basis for these comparisons.

Migrating requires verified SHA-256 fingerprints for the official, Amazon, and F-Droid signing certificates. The existing SHA-1 values cannot be converted to SHA-256; changing the digest alone would cause the comparisons to fail. Please obtain the certificates from trusted sources and update the pinned values together with the digest.
