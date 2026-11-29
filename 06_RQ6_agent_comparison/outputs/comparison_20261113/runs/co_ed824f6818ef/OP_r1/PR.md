# Derive saved SSH keys with PBKDF2 and store random IVs

Encryptor.encrypt currently splits a salted SHA-256 digest into the AES key and IV protecting saved SSH private keys. RVSec flagged the SecretKeySpec and IvParameterSpec constructors without usable diagnostics; I couldn't corroborate its exact findings. In response, I replaced the custom derivation with [recommended PBKDF2](https://www.rfc-editor.org/rfc/rfc8018.html#section-5.2) and a Cipher-generated IV.

Users can unlock earlier records, but older app versions cannot read newly encrypted keys. Legacy reads retain the original constructors in Encryptor.decrypt, so RVSec can still flag those calls.

The app builds and five JVM tests pass. Device behavior, actual older records and RVSec acceptance remain unverified. The copied implementation may need an upstream fix. I chose a version byte and stored IV rather than extra PubKeyBean fields.
