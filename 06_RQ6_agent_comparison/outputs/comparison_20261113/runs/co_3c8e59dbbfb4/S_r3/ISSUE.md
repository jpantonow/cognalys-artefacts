# SHA-1 is used to build the device token and chat message id; switching digests changes what the server receives

A runtime check of the crypto APIs flagged `AeSimpleSHA1.SHA1`, which calls `MessageDigest.getInstance("SHA-1")`. It recommends SHA-256 or stronger.

SHA-1 is used in two places:

- `UserModel` hashes `ANDROID_ID + date` to make the rotating device token. It is sent as `device` in location updates (`PutLocationHandler`) and chat messages. It is also compared against `device` values from the server in `OtherUsersLocationModel`.
- `ChatModel.createNewOutgoingMessage` hashes `message + Math.random()` to make the chat message `identifier`.

Neither use looks security-sensitive. Both are pseudonymous identifiers, not signatures, password hashes or integrity checks, so SHA-1's collision weaknesses don't seem to matter here. I don't think this is an urgent vulnerability.

I did not send a patch. Both values go over the wire to the Critical Maps server, and its code isn't in this repository. Changing to SHA-256 would turn these 40-character hex strings into 64-character ones. If the server validates the length or format, or stores them in a fixed-width column, location updates and chat could stop working. Existing app versions would also produce a different token format from new ones. I couldn't check the server's expectations from here.

Questions for the maintainers:

1. Does the server accept arbitrary-length strings for `device` and `identifier`?
2. If it does, would you like the app moved to SHA-256 to satisfy the check? It is a one-line change in `AeSimpleSHA1` plus an update to the expected value in `AeSimpleSHA1Test`. I'm happy to send that PR.
3. If the server needs 40 characters, SHA-256 truncated to 40 hex characters would keep the format. Alternatively the warning can be accepted and left as is, since these are identifiers rather than security hashes.

There is also a small unrelated detail in `AeSimpleSHA1.SHA1`. It passes `text.length()` as the byte count to `md.update`, which is only correct while every character encodes to one byte in ISO-8859-1. Characters outside that charset become `?`, which is still one byte each, so it works today. Using the encoded array's length would be more robust, but it would not change the output.
