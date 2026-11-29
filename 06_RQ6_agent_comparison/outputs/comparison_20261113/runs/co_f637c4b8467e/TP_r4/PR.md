# Randomize the salt for unknown web users

Today `WebAccessUsers.login` derives a value from the submitted password with a fixed salt when the username is missing, then discards it and rejects the login. RVSec reported that the salt passed to `PBEKeySpec` was not observed to come from a random source. I replaced that fallback with a fresh salt from the existing `SecureRandom` helper because the fixed value is the same for every such attempt.

Existing accounts still use their stored salts for password verification. The app builds with `assembleDebug`; I did not run tests or verify the change with RVSec. Please check whether RVSec traces the salt through its hexadecimal encoding.
