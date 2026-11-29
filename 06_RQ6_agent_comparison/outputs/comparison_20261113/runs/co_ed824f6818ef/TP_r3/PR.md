# Generate an independent IV for encrypted SSH keys

`Encryptor.encrypt` uses `SecretKeySpec` and `IvParameterSpec` with halves of a password-and-salt digest to encrypt an SSH private key. RVSec flagged both calls without a usable explanation. I now derive the key with `SecretKeyFactory` and generate a separate random IV, so the IV no longer depends on the password digest.

New encrypted keys use a versioned record. Earlier app versions cannot read these records; the updated app can still read older keys. The previous constructors remain in `Encryptor.decrypt` to read old records, and RVSec will still report them when that path runs.

The app builds and the unit tests pass. Please check older keys on Android, any readers outside this repository, and whether RVSec recognizes the new key derivation. The copied encryption code may also need an upstream change. I chose a new record format that retains the old reader instead of continuing to write the old format.
