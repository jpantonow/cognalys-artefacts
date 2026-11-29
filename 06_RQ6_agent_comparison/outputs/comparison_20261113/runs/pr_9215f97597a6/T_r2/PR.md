# Require RSA keys of at least 2048 bits for enrollment

Remove the 1024-bit option and reject enrollment requests for RSA keys smaller than 2048 bits. This prevents weak keys from being generated, including when the size comes from managed configuration.

Managed configurations that request a smaller key must be updated for automatic enrollment to succeed.

The Google debug build passed with `build_check`.
