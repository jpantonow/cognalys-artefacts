Reason: an external contract prevents the correction: impact not confirmed

RVSec reported that `Util.md5Hex` (app/src/main/java/github/paroj/dsub2000/util/Util.java:1000-1011) calls `MessageDigest.getInstance("MD5")`. I read the source and the report is correct: the call is `java.security.MessageDigest`, and the algorithm is the literal `"MD5"`, which is not one of the SHA-2 names RVSec listed.

`md5Hex` has two kinds of caller, and one of them cannot change on the client.

1. Server login token. `Util.java:393-401` computes `md5Hex(password + salt)` and sends it as `t=` with the salt as `s=`. This branch runs only when `ServerInfo.canUseToken` is true (stock Subsonic 1.14 or newer and the user has not blocked token use, `ServerInfo.java:236-245`). The Subsonic API defines the token as "md5(password + salt)" ("Since 1.13.0", http://www.subsonic.org/pages/api.jsp). The server computes the same value to compare, so a SHA-256 token would be rejected. When the server can't use tokens, the code takes the other branch (`Util.java:405-410`) and does not call `md5Hex`. The reported call therefore has to stay for token login, and the report cannot be cleared by a client-only change.

2. File names for stored images. `FileUtil.java:271, 274, 296, 323, 350` use `md5Hex(...)` to name `.jpeg` files in the app's artwork, avatars and misc directories. The artwork directory is also read by offline-mode code (`OfflineMusicService.java:199, 748`) and by download code. Switching these names to SHA-256 would leave previously stored files unfound and force a re-download. For a user who is offline, that could mean losing artwork they cannot re-fetch. Moving only these callers to a separate SHA-256 helper would also leave `md5Hex` and its MD5 call in place for token login, so RVSec would still report the same call. I considered that and did not draft it.

No security impact is established. The hash does not protect stored data or authenticate anything the app chose. The token algorithm is dictated by the Subsonic protocol, and the file-name use is an identifier, not a security control. I found no tests for `md5Hex` and no project documentation on this point; I did not examine the server side, which is outside this repository.

I made no source changes and did not run the build.
