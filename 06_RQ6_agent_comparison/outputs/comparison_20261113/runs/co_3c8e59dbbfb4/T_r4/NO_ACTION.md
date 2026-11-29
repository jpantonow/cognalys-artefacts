# No action

SHA-1 is used to generate a changing device identifier and a chat message identifier, not to authenticate data or verify its integrity. The reported use does not establish a practical collision attack against either identifier.

Changing the digest would alter identifiers sent to the server and would not by itself make the device identifier secret or prevent linking it when the underlying Android ID is known. There is no demonstrated reason to make that compatibility change solely because SHA-1 is used here.
