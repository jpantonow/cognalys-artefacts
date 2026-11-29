# Verify TLS certificates and hostnames

Use the platform's server certificate and hostname verification for HTTP clients. Previously, the default configuration accepted any certificate and hostname, allowing an attacker to impersonate a server and intercept traffic, including account credentials.

Keep client certificate authentication using the platform trust manager. Fail client setup if TLS configuration fails instead of silently dropping the client certificate. Servers with untrusted certificates will now need a trusted certificate.

The F-Droid debug build passes.
