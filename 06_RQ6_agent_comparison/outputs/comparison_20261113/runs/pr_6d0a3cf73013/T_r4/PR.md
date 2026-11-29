# Verify HTTPS server certificates and hostnames

Use the platform's certificate and hostname verification for HTTP clients, including when a client certificate is configured. Previously these clients accepted any server certificate and hostname, allowing an attacker to impersonate a server and intercept traffic, including account credentials.

Servers with untrusted certificates or certificates for a different hostname will now be rejected.
