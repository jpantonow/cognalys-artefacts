# Support API key authentication for compatible servers

The app authenticates with a token derived from the user's password using MD5. The Subsonic protocol requires this calculation, so replacing the digest would break authentication with existing servers. Captured tokens can be used to test password guesses offline, and the app reuses the same salt and token across requests for the same credentials.

OpenSubsonic supports API key authentication as an alternative that does not depend on the user's password. Please consider adding it for servers that support it, while retaining the existing authentication methods for compatibility. API keys are still credentials and need a protected connection.

References: [Subsonic API](https://www.subsonic.org/pages/api.jsp), [OpenSubsonic API reference](https://opensubsonic.github.io/docs/api-reference/).
