Reason: an external contract prevents the correction: impact not confirmed

`Util.md5Hex` uses MD5 for a token made from the password and salt in `Util.getRestUrl` ([Util.java:393](app/src/main/java/github/paroj/dsub2000/util/Util.java#L393), [Util.java:1000](app/src/main/java/github/paroj/dsub2000/util/Util.java#L1000)). The [Subsonic API authentication specification](https://www.subsonic.org/pages/api.jsp) requires that MD5 token, so changing the client alone would change the value sent to the server. The same helper also names image files that the app reads back ([FileUtil.java:268](app/src/main/java/github/paroj/dsub2000/util/FileUtil.java#L268)).

The reported algorithm is present, but a specific security impact in this app has not been established. No source change is proposed.
