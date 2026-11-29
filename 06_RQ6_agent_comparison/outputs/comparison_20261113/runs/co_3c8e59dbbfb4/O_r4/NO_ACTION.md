# No action needed for identifier hashing

SHA-1 generates the device token from the Android ID and a date, and generates chat-message identifiers from the message text plus a random value. These values are sent as identifiers; received device tokens are used to group map locations and exclude the user's own location.

The inspected code does not rely on these hashes to authenticate messages or verify content integrity. SHA-1's collision weakness does not demonstrate a vulnerability in these uses. Switching to SHA-256 would change device tokens and expand outgoing identifiers from 40 to 64 hexadecimal characters without addressing a demonstrated security problem.

No source change or maintainer report is warranted for this finding. No build was run because the source is unchanged.
