# Preserve location identifiers when replacing SHA-1

I found that `MessageDigest` hashes the Android ID and date for the device value sent with locations and chat, and hashes each chat message with a random number for its identifier. RVSec reported the SHA-1 call; SHA-1 has known collision weaknesses, and Android recommends SHA-256 for message digests.

I didn't open a pull request because changing the hash also changes the identifiers sent to the service. The app compares returned device values with its current identifier to exclude its own location, so an older value would no longer match.

Can the service accept SHA-256 identifiers while preserving recognition of locations sent by older app versions? If the current behavior is intentional, this issue can simply be closed. Otherwise I'm happy to help prepare a transition once the service's requirements are clear.
