# Generate a fresh salt for each encrypted message

Today `HashUtils` derives an AES key from the entered key and a salt built from that same input and a build value. RVSec reported that the salt passed to `PBEKeySpec` was not observed to come from a random source, and also reported the resulting key at `Cipher.init`. I generate a fresh salt for each new message and include it with the ciphertext; a repeated salt gives the same derived key for the same input. The build value remains part of the authentication.

Recipients using earlier app versions cannot read new messages; updated versions can still read earlier messages. The original derivation remains in the old-message read path, where RVSec will still report it. The app builds; tests were not run. Please check older messages, device behavior and RVSec's recognition of salts read from messages. I chose a versioned message prefix; another versioned format is an alternative.
