# No action needed for SHA-1 identifier generation

SHA-1 is used to derive a device pseudonym from the Android ID and a date, and to generate a chat message identifier from the message and a random value. The device pseudonym accompanies location and chat submissions and lets the app distinguish its own map location from other participants. Neither use verifies integrity, authenticates a user, or stores a password.

SHA-1's known collision weakness does not establish a practical attack on these identifier uses or recovery of the Android ID. Replacing it with SHA-256 would change the identifiers and their transmitted format without addressing a demonstrated vulnerability. No source change or maintainer report is warranted for this finding.
