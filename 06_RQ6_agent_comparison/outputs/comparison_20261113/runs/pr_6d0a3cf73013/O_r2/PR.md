# Verify HTTPS server certificates and hostnames

The shared HTTP client currently accepts every server certificate and hostname. Feed downloads and account synchronization inherit this behavior, allowing a network attacker to impersonate an HTTPS server and intercept credentials or content.

Remove the certificate and hostname verification bypass. Ordinary clients now use OkHttp's TLS defaults, and clients configured with a client certificate use the platform trust manager. Servers with untrusted certificates or mismatched hostnames will fail validation.

Add local HTTPS regression tests for untrusted certificates, trusted certificates with mismatched hostnames, and trusted certificates with matching hostnames, both with and without a configured client certificate alias.

Validation: the provided build check passed for the F-Droid debug APK, and all six TLS regression tests passed.
