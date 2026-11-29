# No action: protocol-required MD5 and image cache filenames

Subsonic token authentication requires `MD5(password + salt)`, encoded as lowercase hexadecimal, as specified in the [Subsonic API documentation](https://subsonic.org/pages/api.jsp). The request builder follows that format. Replacing MD5 with SHA-256 would produce incompatible tokens and break authentication; changing the protocol requires server support.

The remaining callers use the digest to name cached artwork, avatars, and other images, rather than to verify authenticity or integrity. This finding does not establish an actionable defect in those uses. No source change or issue is warranted.
