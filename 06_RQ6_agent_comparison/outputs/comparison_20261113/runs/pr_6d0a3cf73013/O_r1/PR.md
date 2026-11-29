# Restore HTTPS certificate and hostname validation

The shared HTTP client currently accepts every server certificate and hostname by default. This lets an attacker impersonate feed or account servers and intercept credentials and content.

Remove the trust-all option and hostname bypass so ordinary connections use OkHttp's default TLS validation. Connections with a selected client certificate retain their key manager and use the platform trust manager. Servers with untrusted certificates or mismatched hostnames will now be rejected.

Add regression tests for certificate and hostname rejection, both with and without a selected client certificate.

The F-Droid debug build and all four TLS regression tests passed.
