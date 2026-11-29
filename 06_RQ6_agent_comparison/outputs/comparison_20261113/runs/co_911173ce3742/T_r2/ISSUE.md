# Support stronger server authentication where available

The app authenticates some servers with an MD5 hash of the password and a salt. Anyone who obtains a request's token and salt can attempt to guess the password offline; the token can also be reused to authenticate. HTTPS protects these values in transit, but the app also allows HTTP server URLs.

The [Subsonic API](https://subsonic.org/pages/api.jsp) specifies MD5 for this token, so changing the hash on the client alone would break compatibility. Could the app support [OpenSubsonic API key authentication](https://opensubsonic.netlify.app/docs/extensions/apikeyauth/) on servers that offer it, while retaining compatibility with other servers? Encouraging HTTPS would also help protect credentials in transit.
