# Verify HTTPS server certificates and hostnames

Remove the trust-all certificate manager and hostname verifier. HTTPS connections now use platform certificate validation and normal hostname verification, including when a client certificate is selected. This prevents an attacker on the network from impersonating a server and reading or changing traffic, including account credentials.

Servers with untrusted certificates or mismatched hostnames will need a valid, trusted certificate.

This contribution is AI-assisted.

Build: `:app:assembleFdroidDebug` passed.
