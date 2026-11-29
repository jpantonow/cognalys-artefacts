# No action needed for SHA-1 identifier generation

SHA-1 is used to derive a date-varying device label from the Android ID and to generate chat-message identifiers from the message text plus a random value. These values are sent as identifiers in location and chat requests. The app also compares the device label with returned locations to exclude its own marker. Neither use verifies authenticity or message integrity.

The reported algorithm choice alone does not demonstrate a security defect in these uses. Replacing it with SHA-256 would change the values and length of identifiers sent to the server and would require checking API compatibility. No source change or maintainer report is warranted on this evidence.
