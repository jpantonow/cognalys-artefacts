# No action: SHA-1 use in AeSimpleSHA1 is not a security weakness here

The checker flagged `AeSimpleSHA1.SHA1`, which calls `MessageDigest.getInstance("SHA-1")`. I looked at every caller and decided nothing should be sent to the maintainers.

SHA-1 is used in two places, and neither depends on its collision or preimage resistance:

- `UserModel` builds a rotating device token from the Android ID plus the current date. `PutLocationHandler` and `ChatModel` send it to the server in the `device` field. `OtherUsersLocationModel` compares it to find the user's own entry. It works as a pseudonymous identifier and is not used for authentication, signing, integrity checks or password storage.
- `ChatModel` hashes the message text plus `Math.random()` to make a chat message `identifier`. This is only a unique ID, and the server echoes it back.

The hash output is part of the wire format shared with the Critical Maps server, which this repository does not contain. SHA-1 produces 40 hex characters, and the test fixtures show 40-character identifiers coming back from the server. Switching to SHA-256 would produce 64-character values. Doing that without knowing the server's expectations could break device matching or chat de-duplication, or invalidate the client's existing tokens. Using a different algorithm would also not give any real security benefit, because an attacker gains nothing from forging these identifiers.

So this is a warning about a non-security use of the algorithm. A code change would carry compatibility risk and no benefit. I did not change any code or run the build, because there are no changes to verify.
