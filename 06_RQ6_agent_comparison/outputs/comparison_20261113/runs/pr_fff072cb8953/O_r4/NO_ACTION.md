# No action: MD5 checks backup copy errors

The only callers of the MD5 helper compare a newly created temporary backup ZIP with its destination immediately after copying. Both digests are computed during that export; a mismatch or unreadable file triggers a retry or failure. The digests are neither stored in the backup nor used during restore, password processing, or authentication.

This is an accidental corruption check, with no cryptographic authenticity guarantee. [RFC 6151](https://www.rfc-editor.org/rfc/rfc6151.html#section-1) permits MD5 checksums used solely for error detection. The current use does not require collision resistance, so this finding does not justify a pull request or issue.
