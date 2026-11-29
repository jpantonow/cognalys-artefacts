# Randomize PBKDF2 salts for message encryption

`HashUtils` encrypts entered messages using a key derived from the entered key and `APP_SALT`. RVSec reported the nonrandom salt passed to `PBEKeySpec` and the resulting key passed to `Cipher.init`. I include the stored random IV in the PBKDF2 salt, avoiding repeated derivations of the same key when an entered key is reused ([RFC 8018 §4.1](https://www.rfc-editor.org/rfc/rfc8018#section-4.1)).

Recipients using older app versions cannot decrypt new messages. Earlier messages still read: `decode` retries the old derivation after authentication fails, requiring an extra derivation. RVSec still reports the old salt when that compatibility path runs.

`build_check` passed using a writable `ANDROID_USER_HOME`. No tests ran; the module has no test sources or declared test libraries. Device round trips, restored messages and RVSec acceptance remain unverified. I reused the stored IV rather than adding a separate salt field.
