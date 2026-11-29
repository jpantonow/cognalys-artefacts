# Restore HTTPS certificate and hostname validation

The shared HTTP client currently accepts every server certificate and hostname, including for account synchronization. This lets an attacker impersonate an HTTPS server and read or alter traffic, including account credentials.

Remove the certificate and hostname verification bypass. Ordinary connections use OkHttp's default TLS configuration, and connections using a client certificate use the platform trust manager. Servers with untrusted certificates or mismatched hostnames will now fail validation.

Add regression tests for rejecting untrusted certificates and mismatched hostnames, both with and without a client certificate configured.

Validation: the provided build check passed for `:app:assembleFdroidDebug`. All four new tests passed with `testGithubReleaseUnitTest` on Java 17.
