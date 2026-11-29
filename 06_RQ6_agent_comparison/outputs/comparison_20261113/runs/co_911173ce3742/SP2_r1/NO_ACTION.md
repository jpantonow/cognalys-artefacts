Reason: an external contract prevents the correction: impact not confirmed

RVSec reported `MessageDigest.getInstance("MD5")` in `Util.md5Hex` (app/src/main/java/github/paroj/dsub2000/util/Util.java:1006). The report is real: the call asks for MD5. The code is in this repository's own module, and no suppression or comment marks it as deliberate.

`md5Hex` has two kinds of caller, and I examined all of them (searched `md5Hex` across app/src):

1. Subsonic login token. `Util.getRestUrl` (Util.java:398) sends `s=<random salt>&t=md5Hex(password + salt)` when `ServerInfo.canUseToken` is true (domain/ServerInfo.java:236). The Subsonic API documentation (https://www.subsonic.org/pages/api.jsp) says: "t: (Since 1.13.0) The authentication token computed as md5(password + salt)". The server computes the same MD5 and compares it. A SHA-2 token would be rejected by the server, so a client-only change cannot be made. The only alternative the code has is the `p=` plain-password parameter (Util.java:407), which is weaker. The salt comes from `SecureRandom` (Util.java:397, 1562).

2. Cover-art cache file names in `FileUtil` (lines 271, 274, 296, 323, 350). The hash only names local `.jpeg` files in the art, avatar and misc directories. No secret or integrity decision depends on it, so there is no security impact there.

Why I am sending nothing: the reported call has to stay MD5 for the token path. Switching only the file-name callers to SHA-256 would leave `md5Hex` and its `getInstance("MD5")` call unchanged for every server login, so the report would still fire. It would also rename every cached cover file, orphaning existing ones and breaking the legacy move from the hashed art file into the album directory (FileUtil.java:279-284), for no gain. Maintainers of other projects have said they would not take that trade for cache-only hashes. I could not check the Subsonic server side, only its published documentation.
