The MD5 digest is required by the Subsonic authentication protocol to compute the token from the password and salt. Replacing it with another digest in the client would cause authentication to fail with compatible servers.

The other uses generate local image-cache filenames, not security checks. Changing those names would invalidate existing cache entries without addressing the protocol requirement. No change is proposed for this report.
