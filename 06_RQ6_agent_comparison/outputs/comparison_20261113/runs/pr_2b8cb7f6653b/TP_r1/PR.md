# Generate a random salt for each encoded message

Today I see `PBEKeySpec` derive the encryption key from the entered key and a salt made from that same input and the app's build-time value. RVSec reported that the salt was not observed to come from a random source, and also reported the resulting key at `Cipher.init`. I added a random component for each new message; this avoids deriving the same key whenever the same input is used.

People using older versions cannot decode newly encoded messages. Earlier messages still decode: `HashUtils.decode` retains the old derivation when reading them, and RVSec will still report that derivation whenever it runs.

The app builds; I did not run tests. Please check older messages, shared messages on devices, and whether RVSec recognizes the new salt. I chose a marked message format with a legacy fallback; an alternative is a different versioned framing.
