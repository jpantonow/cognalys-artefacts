# No action: SHA-1 use in AeSimpleSHA1

The runtime checker flagged `AeSimpleSHA1.SHA1`, which calls `MessageDigest.getInstance("SHA-1")`. I looked at every caller and decided not to send a pull request or an issue.

## What the hash is used for

- `UserModel` hashes the Android ID plus a date string. The result is the rotating "device" token sent with location updates and chat messages.
- `ChatModel` hashes the message text plus `Math.random()`. The result is the message "identifier".

Both values are opaque identifiers that the server and other clients compare for equality. They are not used for signatures, integrity checks, password storage or authentication. Nothing depends on SHA-1 resisting collisions or preimage attacks, so the known weaknesses of SHA-1 don't create a vulnerability here. The checker's warning is a generic algorithm-name check, not a finding about how the app behaves.

## Why I'm not changing it

Switching to SHA-256 would change what the app sends to the server. Tokens and identifiers would go from 40 to 64 hex characters. The server isn't in this repository, so I can't tell whether it validates, truncates, or stores these fields with a fixed length. A change that looks harmless in the client could make the server reject requests or break device matching.

The hash gives no security benefit here, and the wire-compatibility risk can't be checked from this repo. A change would only be worth proposing if the server maintainers confirmed that longer values are accepted. I didn't run the build, because no code was changed.

If the maintainers do want to silence the warning, the safer route is to agree the format with the server first.
