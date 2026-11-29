# Generate a random salt for unknown web users

Today, `WebAccessUsers` derives a hash from the submitted password even when the username is unknown, using a fixed salt before rejecting the login. RVSec reported that the salt passed to `PBEKeySpec` was not observed to come from a random source. I replaced the fixed fallback with the existing secure random generator because a fixed value is not a random salt; the resulting hash is discarded for an unknown user.

Existing accounts continue to use their stored salts and hashes. The app builds with `assembleDebug`; tests were not run. Please check on a device and with RVSec whether it recognizes the generated salt after conversion to text, and check any account records created outside the app's normal writers.
