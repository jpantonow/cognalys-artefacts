# Hash device token and chat identifier with SHA-256

`AeSimpleSHA1` called `MessageDigest.getInstance("SHA-1")` to hash two strings: the Android ID plus a date (the daily device token in `UserModel`), and the chat text plus `Math.random()` (the message identifier in `ChatModel`). Both hashes are sent to the server. RVSec reported the SHA-1 call, and SHA-1 is no longer considered collision-resistant. I'm sending this because RVSec found the call. I haven't shown any attack on these values.

The class and method are now `AeSimpleSHA256.SHA256`, they use `"SHA-256"`, and both callers and the unit test are updated. The test's expected value is the SHA-256 of "probe". The rest of the method is unchanged. SHA-256 is available on every Android API level, so minSdk 26 is fine.

Users will see no difference in the app, but the token and identifier are now 64 hex characters instead of 40. The token is only held in memory and compared with the `device` values the server returns, so nothing stored on the phone is affected. I couldn't check whether the server or other clients limit the length of these fields, so please confirm that before merging. The project builds with `assembleDebug`. I didn't run the unit tests or try the app on a device.

I renamed the class and method because they named the old algorithm. If you'd rather keep the old names, that's a quick change.

AI assistance was used for this contribution.
