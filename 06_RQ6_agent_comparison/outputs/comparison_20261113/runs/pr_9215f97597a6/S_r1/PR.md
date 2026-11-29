# Fall back to the default RSA key length when the managed configuration value is unsupported

The auto-enrollment worker reads `rsa-key-length` from the managed configuration as a plain integer and passes it straight to the RSA key generator. Nothing checks it. A value such as 0, 512 or 3000 makes key generation fail with an invalid key size error. The exception is caught and logged, so the certificate is never requested. The only trace is a log line, and the enrollment fails again on every run.

The interactive screen avoids this because it only offers the lengths in the `rsa_lens` list (1024, 2048, 4096, 8192). This change applies the same list to the managed configuration value. If the configured length is not in the list, the worker logs a warning and uses the default length (4096), so enrollment still goes ahead.

The change is confined to `CertInstaller.java`. The lengths offered in the UI and the default length are unchanged. 1024 is still accepted because the UI offers it. Whether to drop it is a separate decision for the maintainers.

I ran the project's build check (debug build). It passed. I did not run the app or test auto-enrollment on a device with a managed configuration.

AI use: this contribution is AI-assisted.
