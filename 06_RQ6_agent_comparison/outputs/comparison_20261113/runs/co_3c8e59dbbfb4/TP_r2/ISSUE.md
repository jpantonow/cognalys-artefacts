# Plan a transition from SHA-1 for device and chat identifiers

I found that the app uses `MessageDigest` with SHA-1 to create a device identifier from the Android ID and date, and a chat identifier from the message and a random value. RVSec reported the SHA-1 call; Android recommends SHA-256 when compatibility permits.

I didn't open a pull request because changing the digest also changes identifiers sent to the service. A location returned with the previous device identifier would no longer match the current identifier when the app filters out its own location.

How should the service and app handle existing identifiers during a transition to SHA-256? If keeping SHA-1 here is intentional, this issue can simply be closed. Otherwise I'm happy to help implement an agreed transition.
