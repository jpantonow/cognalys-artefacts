# No action: MD5 is required for Subsonic compatibility

The authentication code computes MD5(password + salt), as required by the [Subsonic API](https://subsonic.org/pages/api.jsp). Replacing it with SHA-256 would produce tokens that existing servers reject. Changing the authentication algorithm requires a protocol supported by both client and server.

The remaining uses generate filenames for cached artwork, avatars, and other images. These hashes are cache keys, not integrity checks or password storage. Changing them would change existing cache paths without addressing a demonstrated security problem. This finding does not warrant a source change or a maintainer report.
