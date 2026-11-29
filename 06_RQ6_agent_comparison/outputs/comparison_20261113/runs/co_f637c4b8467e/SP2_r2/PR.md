# Pass random salt bytes directly to PBEKeySpec in WebAccessUsers

When a web account password is hashed, `derive` builds a `PBEKeySpec` whose salt is the ASCII bytes of a hex string (`salt.toByteArray()`). The login check for an unknown username also used a constant all-zero salt. RVSec reported that this salt was not seen coming from a random source.

New salts are now a 24-byte array filled by `SecureRandom`, passed to `PBEKeySpec` as is. It is stored as `v2:` plus hex. The unknown-username check uses a fresh random salt, so it does the same work. Iteration count, key length and the password are unchanged.

Existing accounts keep working. Salts without the `v2:` prefix are still read as ASCII bytes, so current hashes, and the fixture in `test-lifecycle.py`, verify as before. Those accounts only move to the new form when the password is reset, so RVSec can still report that call for them. Older app versions can't read accounts saved in the new form.

The project builds with this change (`assembleDebug`). I added no tests: `WebAccessUsers` needs an Android `Context`. I haven't run the app or tested on a device. Whether to migrate old accounts at login is the maintainer's call; I left it out to keep the change small.

AI-assisted.
