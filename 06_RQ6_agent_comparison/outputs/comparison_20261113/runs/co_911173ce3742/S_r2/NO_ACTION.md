# No action: MD5 in `Util.md5Hex` is required or harmless

The runtime checker flagged `Util.md5Hex` because it uses MD5 instead of a SHA-2 digest. I looked at every caller and decided not to send a pull request or an issue.

**Server authentication token (`Util.java`, around line 398).** The Subsonic API's token authentication is defined as `t = md5(password + salt)`, with the random salt sent as `s`. The server computes the same MD5 and compares the two values. If the client used SHA-256, the server would compute a different value, and every login on a token-capable server would fail. The digest algorithm is part of the protocol, so the client cannot change it. When the server doesn't support tokens, the app already uses the older `enc:` hex-encoded password. Moving away from MD5 here would need a change to the Subsonic protocol and to the servers. That is outside this project.

**Cache file names (`FileUtil.java`, the `.jpeg` paths for album art, avatars, playlists and podcasts).** Here MD5 only turns a path, URL or title into a fixed-length file name. It is not used for integrity or secrecy, so a collision-resistant hash adds no security. Switching to SHA-256 would change every cache file name. Every user would lose their cached images and have to download them again, with no benefit.

Because the one security-relevant use is fixed by the protocol and the other uses are harmless, a code change would either break logins or only cause churn. I made no code changes and did not run the build.
