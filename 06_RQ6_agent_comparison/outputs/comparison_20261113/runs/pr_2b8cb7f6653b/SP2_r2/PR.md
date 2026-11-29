# Use a random per-message salt for the PBKDF2 key in HashUtils

RVSec flagged the `PBEKeySpec` built in `HashUtils.deriveKey`: its salt was the app salt plus the user's salt, so every message with the same key got the same derived AES key. It also flagged the `Cipher` in `encode`, because its key came from that call.

`encode` now fills 16 bytes from `SecureRandom`, passes them as the `PBEKeySpec` salt, and writes them in front of the IV and ciphertext. `decode` reads the salt back from the message. The app salt moves into the GCM associated data, so it still has to match. This should also resolve the `Cipher` report.

Messages from earlier versions still decode: if a message does not open in the new layout, `decode` falls back to `deriveLegacyKey`, the old derivation. That call stays only for this and runs only then, so RVSec will still report it when it does. Messages written now are longer, and earlier app versions cannot read them.

The project builds (`build_check` passed). I didn't run the app or test on a device. Maintainer choice: the app salt could instead be dropped; I kept it as associated data.
