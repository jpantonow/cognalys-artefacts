# Verify TLS certificates and hostnames

Use normal server certificate and hostname verification for HTTP clients, including connections that use a client certificate. Previously, the default client accepted any certificate and hostname, allowing an attacker on the network to impersonate a server and intercept traffic. Servers with invalid or untrusted certificates will now fail to connect.
