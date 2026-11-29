# SHA-1 identifiers in AeSimpleSHA1

I found that `AeSimpleSHA1` uses Java's `MessageDigest` with SHA-1 to hash the Android ID and date for the device identifier, and chat text and a random value for each message identifier. RVSec reported the SHA-1 call; SHA-256 would avoid using SHA-1, whose collision resistance has been weakened, although I haven't established a security impact for these identifiers.

I didn't open a pull request because changing the digest also changes identifiers sent to the service, and the app compares returned location identifiers with its current device identifier. An older location could therefore appear as another user's location after an update.

Could the service and clients support a transition to new identifiers while older locations and clients remain usable? If the current behavior is intentional, this issue can simply be closed.

Otherwise I'm happy to help implement a transition once the identifier format and rollout are agreed.
