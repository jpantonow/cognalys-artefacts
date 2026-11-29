# Name cached image files with SHA-256 instead of MD5

I reviewed `Util.md5Hex`, which calls `MessageDigest.getInstance("MD5")`. RVSec reported that call. It has two kinds of callers. `FileUtil` uses it to build the `.jpeg` file names for cached playlist, podcast and album art, avatars and misc images. `Util.getRestUrl` uses it for the Subsonic login token.

This change adds `Util.sha256Hex`, which uses `MessageDigest.getInstance("SHA-256")`, and switches the five `FileUtil` file-name callers to it. The change is made because RVSec reports the call; I found no security impact in how these names are used. Those images can be downloaded again, and nothing else in the app computes or compares the names. Existing files under the old MD5 names are no longer found. The art is fetched again when needed, and the existing cache cleanup and "clear cache" actions remove the old files.

I left `md5Hex` in place for the login token, because the Subsonic API defines it as `md5(password + salt)` (https://www.subsonic.org/pages/api.jsp). RVSec will therefore still report `md5Hex` whenever a token is built.

The project builds (`build_check` passed). I haven't run it on a device. Someone should check how the app behaves offline right after updating. Artwork that was cached only under the old names will show as missing until it is fetched again.
