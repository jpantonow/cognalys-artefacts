# Hash device token and chat identifier with SHA-256

I ran the app under RVSec, which reported the `MessageDigest.getInstance("SHA-1")` call in `AeSimpleSHA1`. That helper hashes the Android ID plus a date string into the device token sent with location and chat requests, and hashes the chat text plus a random number into the message identifier. SHA-1 is deprecated for security use, and RVSec expects SHA-256, SHA-384 or SHA-512 there.

This PR switches the call to `MessageDigest.getInstance("SHA-256")`. Because the class and method names stated the old algorithm, I renamed them to `AeSimpleSHA256.SHA256` and updated both callers (`UserModel`, `ChatModel`) and the unit test, which now expects the SHA-256 hex of "probe". Nothing is persisted, and I found no other reader of these values in this repository.

Users will see no change, but the token and identifier are now 64 hex characters instead of 40, and a new token is sent to the server. I could not check the server, so please confirm it accepts that length before merging. Older app versions keep sending SHA-1 values.

`assembleDebug` builds successfully. I did not run the unit tests or test on a device.
