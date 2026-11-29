# No action: SHA-1 use in the hashing helper

The runtime checker flagged the SHA-1 digest in the `AeSimpleSHA1.SHA1` helper, which prefers SHA-256 or stronger. I looked at every caller and decided that neither a pull request nor an issue is worth sending.

## How SHA-1 is used

There are three call sites, and none of them depends on SHA-1's collision resistance:

- `UserModel` hashes the Android ID plus a date string into a "changing device token". The token is only an opaque, daily-rotating identifier sent to the Critical Maps server. It is not checked against anything the app holds.
- `ChatModel` hashes the message text plus `Math.random()` into a per-message identifier. This is a unique-looking ID, not a signature or integrity check.
- The unit test pins the output for the string "probe".

No hash is used for authentication, signature verification, integrity checking or password storage. The attacks that make SHA-1 unsuitable for those uses (collisions, chosen-prefix attacks) give an attacker nothing here. Recovering the Android ID from a token would need a preimage attack, which is still infeasible for SHA-1. The only input an attacker could guess is a date.

## Why I didn't change the code

Switching to SHA-256 would change the length of the device token and the message identifier from 40 to 64 hex characters. Both values go to the Critical Maps backend and come back in the location and chat responses, and the app compares the returned device token with its own. I couldn't find the server's API documentation or source, so I can't tell whether it validates the length or stores these values in a fixed-width field. An older client with a 40-character token would also look different from a newer one. A break would show up as lost chat or location data in production. The change would remove a warning but wouldn't make the app any safer.

I didn't open an issue either. Nothing is broken, and the only open question is for the backend maintainers: whether the server tolerates 64-character tokens. That would only matter if they decided to change the hash anyway, and I'd leave that call to them.

I ran no build, because I made no code changes.
