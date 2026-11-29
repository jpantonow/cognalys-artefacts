# Use a random salt for the unknown-user password check in WebAccessUsers.login

In `WebAccessUsers.login`, when the submitted username matches no account, the password is still run through `derive` so a failed login takes about as long as a real one. That call built a `PBEKeySpec` with the fixed salt `"0".repeat(48)`. RVSec reported that the salt given to `PBEKeySpec` was not observed to come from a randomized source.

I replaced the fixed salt with `random()`, the existing `SecureRandom`-based helper that already makes every stored account salt. It returns the same length (48 hex characters), so the work done is unchanged. The result is only used for the timing step: an unknown user still gets a 401.

Stored salts, stored hashes and the other `derive` call sites are untouched. Existing accounts keep verifying, and the 210,000 iterations and the 256-bit key length are unchanged. Real account salts are `SecureRandom` bytes hex-encoded to a string and then passed on as that string's bytes. I could not confirm whether RVSec can follow that path, so it may keep reporting those calls. Changing it would alter the bytes behind every stored hash.

The project builds (debug build passed). I did not run tests or try it on a device. AI assistance was used for this contribution.
