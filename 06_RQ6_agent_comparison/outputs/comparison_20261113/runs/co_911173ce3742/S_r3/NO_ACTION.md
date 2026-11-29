# No action: MD5 use in `Util.md5Hex` is intentional

The runtime checker flagged `Util.md5Hex` for using MD5 instead of a SHA-2 digest. I looked at every caller and decided nothing should be sent to the maintainers.

**Server login token (`Util.java`, around line 398).** The app sends `t = md5(password + salt)` together with the salt `s`. This is the token authentication defined by the Subsonic REST API (1.13.0 and later), and the Subsonic-compatible servers this app talks to (Subsonic, Madsonic, Airsonic and others) check exactly that value. Switching to SHA-256 would make the token fail on every server, so login would break. The client can't change this. A change would have to come from the Subsonic API itself. The app already falls back to the older `enc:` hex password form for servers that can't use tokens, and that fallback is weaker than the token.

**Cache file names (`FileUtil.java`).** The other callers use the digest only to build a stable file name for cached cover art, avatars and similar images. No security property depends on it, because collisions and preimages don't matter for a local cache key. Moving to SHA-256 would change every cache file name. Users would lose their cached artwork and the app would download it again, in exchange for no real benefit.

The finding is a policy-level warning about the algorithm name. In this code MD5 is required by the protocol for one use and harmless for the other. I made no code change and have no issue to file.
