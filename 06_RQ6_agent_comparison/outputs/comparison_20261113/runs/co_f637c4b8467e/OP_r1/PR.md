# Randomize the fallback salt for unknown web users

In `WebAccessUsers.login`, unknown usernames pass a fixed salt to Java's `PBEKeySpec` while deriving the submitted password. RVSec reported that this salt did not come from a randomized source. I replaced that fallback with the existing `random()` helper, which uses `SecureRandom`.

I made this change only to address the report: that dummy result is discarded. People entering an unknown username still receive 401. Existing accounts retain their stored salts and hashes without a migration.

The supplied build command passed. I added no unit test for this salt-source swap and did not run tests. Device login and RVSec acceptance remain unverified.
