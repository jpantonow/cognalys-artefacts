# Randomize the salt for unknown-user login attempts

Today `WebAccessUsers` derives a hash from the supplied password even when the login name does not match an account. RVSec reported that the salt passed to `PBEKeySpec` was not observed to come from a randomized source. I replaced the fixed salt used for that unknown-user calculation with a fresh salt from the existing `SecureRandom` helper. The calculated hash is discarded, so I made this change in response to RVSec's report rather than a demonstrated impact on stored passwords.

Existing accounts continue to use their saved salts and hashes. The project builds with `assembleDebug`; I did not run tests. Please check login with existing accounts and unknown names on a device, and whether RVSec recognizes the generated salt and the salts read back from storage.
