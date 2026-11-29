No action: the MD5 use in `Util.md5Hex` is required by the protocol or is non-security, so no issue or PR should go to the maintainers.

`md5Hex` has two kinds of callers.

1. Subsonic token authentication (`Util.java`, around line 398). The Subsonic and Madsonic REST API defines the login token as `md5(password + salt)`. The server computes the same MD5 and compares. Switching this call to SHA-256 would make the token mismatch and break login on every server that supports token auth. The only alternative is the legacy `p=enc:` password parameter, which is worse. The client can't change this without a protocol change on the server side.

2. Cache file names in `FileUtil` (album art, avatars, playlist and podcast covers). The hash only turns a path, title, username or URL into a stable file name. It is not used for integrity or secrecy, so a collision-resistant hash adds nothing. Changing the algorithm would also change every cache file name. Users would re-download all cached cover art, and the old files would be orphaned on disk. That is a real cost for no security benefit.

The checker's complaint is a generic "MD5 is weak" signal. It doesn't apply to either use here. If the project ever wants to quiet it, the least risky route is to keep MD5 for the protocol token and leave the cache naming as it is. That is a judgement call for the maintainers, not a defect to report.
