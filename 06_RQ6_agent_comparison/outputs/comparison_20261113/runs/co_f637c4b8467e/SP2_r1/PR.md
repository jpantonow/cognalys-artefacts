# Pass random salt bytes directly to PBKDF2 in WebAccessUsers

`WebAccessUsers.derive` builds a `PBEKeySpec` from the password and a salt that is the ASCII bytes of a hex string; the string comes from `SecureRandom`. For unknown logins the salt was the constant `"0".repeat(48)`. RVSec reported that the salt reaching this call was not observed to come from a randomized source.

New and reset accounts now generate the 24 salt bytes with `SecureRandom` and pass that array to `PBEKeySpec`. The hex of the same bytes is stored as before, and the unknown-user check uses a random per-process salt instead of a constant. Accounts get a new `rawSalt` flag in the stored JSON, so a salt is decoded from hex only when it was created this way.

Accounts saved by earlier versions have no flag and still verify with the old derivation, so no one is locked out. They keep using it until the password is reset. RVSec will still report `derive` on login, because the stored salt is decoded from preferences, which it cannot trace. Older app versions cannot verify new or reset accounts.

The project builds (`build_check` passed). I did not run tests or try it on a device. I added no unit test because `WebAccessUsers` needs an Android `Context`.

AI assistance was used for this contribution.
