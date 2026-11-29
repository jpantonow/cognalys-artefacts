# Randomize the salt for unknown web users

Today `WebAccessUsers` uses `PBEKeySpec` to derive a hash from the submitted password during web login. RVSec reported that the salt passed to that call was not observed to come from a random source. For an unknown username, the code uses a fixed salt for a dummy calculation; I changed that fallback to use the existing secure random generator because RVSec reported the call. The dummy result is discarded, so I have not established a security impact from the fixed salt.

Existing accounts still use their saved salts, and unknown usernames still receive an authentication failure. The project builds with `assembleDebug`. I have not checked this on a device or rerun RVSec; please verify that RVSec recognizes the generated salt and that accounts from earlier versions still sign in.
