# Restore HTTPS certificate and hostname validation

The shared HTTP client currently accepts every server certificate and hostname by default. This lets an attacker impersonate HTTPS servers and intercept feed contents or account credentials.

Remove the trust-all option and permissive hostname verifier. Requests use OkHttp's normal TLS validation, including when a client certificate is configured through Android KeyChain. Servers with certificates that the device does not trust will now fail validation.

Add regression tests for rejecting an untrusted server certificate and a mismatched hostname, both with and without a client certificate configured.

The app builds successfully with the supplied build check (`:app:assembleFdroidDebug`). Both TLS regression tests pass.
