# No action needed for MD5 use

The authentication token is calculated as MD5(password + salt), as required by the [Subsonic API](https://www.subsonic.org/pages/api.jsp#authentication). Replacing MD5 with SHA-256 would produce incompatible tokens and prevent authentication with supported servers.

The other calls generate filenames for cached artwork, avatars, and miscellaneous images. These hashes are cache keys, not integrity checks or authentication decisions. Changing them would alter existing cache filenames without addressing a demonstrated security problem. No source change or maintainer report is warranted for this finding.
