# Generate a fresh salt for each encrypted message

I found that HashUtils uses the entered key and a build-time value as the salt for PBEKeySpec. RVSec reported that this salt was not observed to come from a random source and also flagged the resulting key at Cipher.init. Reusing the same entered key produces the same derivation salt. I generate a fresh salt for each entered message and include it with the encrypted data; the entered key and build-time value still contribute to the derived key.

People using older versions cannot read newly encrypted messages. This version can read earlier messages: the old derivation remains in the decode path, and RVSec still reports that derivation when an older message is decoded. I built the app; please check messages from older installations, device behavior, and RVSec's results. The new messages use a version prefix; an alternative would be a different versioned format.
