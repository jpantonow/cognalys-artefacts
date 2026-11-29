# Randomize the salt for unknown web usernames

In `WebAccessUsers.login`, an unknown username still triggers PBKDF2 on the supplied password, using 48 fixed zero characters as the salt passed to Java's `PBEKeySpec`. RVSec reported that this salt lacked a randomized source. I switched that fallback to the existing `random()` helper, which uses `SecureRandom`.

I made this change only to address the report: that dummy hash is discarded and never authenticates a user. Users with unknown usernames still receive the same rejection. Stored account salts, hashes and migration paths are unchanged.

The app builds with `build_check`. I added no unit test for this change of salt source and did not run tests. Device login, upgrades with existing accounts and RVSec acceptance remain unverified.
