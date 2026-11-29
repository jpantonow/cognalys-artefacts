# Support API key authentication for compatible servers

The app authenticates Subsonic requests with an MD5 hash of the password and a salt. Someone who obtains a request URL can test password guesses offline; the app also reuses the same salt and token for subsequent requests. HTTPS protects them in transit, but request URLs can also be exposed in logs.

The [Subsonic API](https://subsonic.org/pages/api.jsp) requires MD5 for its token authentication, so switching the digest alone would break compatibility. Could the app support [OpenSubsonic API key authentication](https://opensubsonic.github.io/docs/api-reference/) where the server offers it, while retaining the existing method for other servers? A separate API key limits password exposure and can be revoked independently.
