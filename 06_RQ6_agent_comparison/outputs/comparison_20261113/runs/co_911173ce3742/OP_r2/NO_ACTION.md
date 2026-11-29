Reason: an external contract prevents the correction

Confirmed: RVSec's reported MD5 argument is present on Java's `MessageDigest.getInstance` in `app/src/main/java/github/paroj/dsub2000/util/Util.java:1006`. The authentication caller hashes the password followed by the salt and places the result in the request's `t` parameter (`app/src/main/java/github/paroj/dsub2000/util/Util.java:398`, `app/src/main/java/github/paroj/dsub2000/util/Util.java:404`).

Confirmed: the [Subsonic API's Authentication section](https://www.subsonic.org/pages/api.jsp) specifies exactly this MD5 calculation, using UTF-8 and lowercase hexadecimal. Inferred: substituting SHA-256 would break authentication with servers implementing that contract. Changing only the image filename callers (`app/src/main/java/github/paroj/dsub2000/util/FileUtil.java:271`, `:274`, `:296`, `:323`, `:350`) would leave the authentication use of MD5 intact.

Unknown: a security impact attributable to this algorithm choice is not established by the inspected callers and protocol documentation. I left the source unchanged and did not run the build or tests.
