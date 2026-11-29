# No action needed for MD5 usage

The authentication token is computed from the password followed by a random salt, as required by the [Subsonic API](https://subsonic.org/pages/api.jsp). Replacing MD5 with SHA-256 would produce tokens that existing servers do not accept. This is a protocol constraint, so an algorithm substitution in the client is not an appropriate fix.

The remaining calls generate filenames for cached artwork, avatars, and other images. These hashes are not used to verify integrity or make authorization decisions. Changing them would change cache filenames without addressing a demonstrated security problem. No code change or issue is warranted for this report.
