# Use a random salt for each encrypted message

`PBEKeySpec` derives the message encryption key from the shared key and a build-time salt. RVSec reported that the salt was not observed to come from a random source, and also reported the resulting key at `Cipher.init`. I add a fresh random salt to each new message, giving repeated uses of the same shared key different derived keys.

People using older versions cannot decode new messages; this version can still decode older messages. The original derivation remains in `decode` for old messages and after a new-format decode fails; RVSec will still report it when that fallback runs. The app build passed; tests were not run. Please check devices, older messages, recipients and whether RVSec recognizes the new salt.

I chose a marked message format with the salt included; an alternative is a different versioned format.
