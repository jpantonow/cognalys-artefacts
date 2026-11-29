# No action needed for OTP HMAC usage

These findings do not warrant an issue or pull request. HMAC-SHA-1 is part of the TOTP protocol described in [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238#section-1.2). The app lets users select SHA-1, SHA-256, or SHA-512 to match the service verifying their codes. Substituting another hash for SHA-1 would produce different codes and break authentication for services expecting SHA-1.

The `RAW` key label follows the [RFC's reference implementation](https://www.rfc-editor.org/rfc/rfc6238#appendix-A). It wraps the supplied secret bytes; the separately selected HMAC algorithm performs the computation. The label does not select a weaker hash or bypass HMAC. Changing it alone would not strengthen the computation.

All 18 RFC 6238 test vectors passed against the existing implementation on the host JVM, covering all three hash choices. No source files were changed, and the Android app build was not run.
