Reason: an external contract prevents the correction: impact not confirmed

RVSec reported `MessageDigest.getInstance("MD5")` in `Util.md5Hex` (`app/src/main/java/github/paroj/dsub2000/util/Util.java:1006`). I read the whole file. The call is the real `java.security.MessageDigest` (imported at line 79). The algorithm is a literal in the method, so the report is accurate: the method uses MD5.

`md5Hex` has two kinds of caller. I searched the repository for `md5Hex` and `MessageDigest` and found no other callers (confirmed):

1. **Subsonic login token** (`Util.java:398`). `getRestUrl` computes `md5Hex(password + salt)` and sends the result as `t`, with the salt as `s`. The Subsonic API defines this token as `md5(password + salt)`, a 32-character hex string of the MD5 hash, introduced in API 1.13.0 (https://www.subsonic.org/pages/api.jsp). The server computes the same value to check it. This path is only used when `ServerInfo.canUseToken` is true (`ServerInfo.java:236-246`). A client cannot switch it to SHA-256 on its own, because the server would reject the token.
2. **Artwork file names** (`FileUtil.java:271, 274, 296, 323, 350`). The MD5 hex string names `.jpeg` files in the app's artwork, avatars and misc folders. These folders are under `getExternalFilesDir` (`FileUtil.java:522-523`). The hash is not used for any security decision. It is a file-name key.

**Why I'm sending nothing.** The MD5 in `md5Hex` is fixed by the Subsonic token protocol. A pull request could move only the file-name callers to a SHA-256 helper. Then `md5Hex` would still call `MessageDigest.getInstance("MD5")` for the token, so RVSec would still see the same call and value at the reported method. The change would also orphan the existing artwork files. `getHexAlbumArtFile` (`FileUtil.java:295-297`) is used to find and rename old files by name (`FileUtil.java:279-285`). The maintainers of other apps have declined similar changes for file-name hashes that do no security work.

I found no security impact here. The token is salted and its format is fixed by the protocol. The file names protect nothing. I made no source edits.

Not examined: how non-stock servers handle login. The code sends an obfuscated password instead of a token for those servers (`Util.java:405-410`). That is outside this report.
