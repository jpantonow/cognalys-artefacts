# Hash device token and chat identifier with SHA-256

The app calls `MessageDigest.getInstance("SHA-1")` in `AeSimpleSHA1` to hash the Android ID plus a date (the `device` value sent with location and chat requests) and a chat message plus a random number (the chat `identifier`). RVSec reported the SHA-1 call, and SHA-1 is no longer considered collision resistant.

The helper now uses SHA-256 (available on every Android version) and keeps the first 20 bytes, so both values are still 40 hex characters long and the JSON sent to the server keeps its shape. I renamed the class and method to `AeSimpleSHA256.truncatedSHA256` and updated `UserModel` and `ChatModel`; the unit test now expects the SHA-256 value for "probe".

The values change once for every client, so other users will briefly see a new device id for this user. I only ran the build, which passed; I did not run the tests or try a device. Please check that the server doesn't depend on the old SHA-1 values. If it is happier with a full 64-character digest, that is the alternative to truncating.

AI assistance was used for this contribution.
