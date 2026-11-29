# Hash device token and chat identifier with SHA-256

I ran the app under RVSec, which reported the `MessageDigest.getInstance("SHA-1")` call in the string-hashing helper in `utils`. That helper hashes the Android ID plus a date string to make the rotating device token sent with location and chat requests. It also hashes the chat text plus `Math.random()` to make the message identifier. I changed the call to `MessageDigest.getInstance("SHA-256")`, which Android supports from API level 1. SHA-1 is deprecated by NIST, and SHA-2 is the approved replacement.

Because the class and method names said SHA-1, I renamed them to `AeSimpleSHA256` and `SHA256`. I updated `UserModel`, `ChatModel` and the existing unit test, whose expected value is now the SHA-256 hex of "probe".

Peers will notice nothing except that the device token and message identifier are now 64 hex characters instead of 40. The app only compares the token to the tokens the server returns, to skip its own location. I did not check the server, which is not in this repository. Please confirm that api-gw.criticalmaps.net accepts the longer values, for example if it limits the field length. Older clients keep sending 40-character values.

The project builds with this change. I did not run the unit tests, and I did not test on a device.

AI assistance was used for this contribution.
