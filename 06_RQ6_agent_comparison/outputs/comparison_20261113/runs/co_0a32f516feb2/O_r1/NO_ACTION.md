# Preserve the existing TOTP algorithms

No pull request or issue is warranted for these findings. HMAC-SHA1 is part of [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238#section-1.2), and the app lets users select SHA-1, SHA-256 or SHA-512 to match their service. Replacing SHA-1 would produce different codes and break authentication for services that require it.

The `RAW` key label matches the [RFC's reference implementation](https://www.rfc-editor.org/rfc/rfc6238#appendix-A). The MAC algorithm is selected explicitly before the key is supplied; this label does not disable HMAC or change its hash algorithm. These findings do not demonstrate a security defect in this use.

All 18 RFC 6238 test vectors passed against the existing implementation on the host JVM. No source files were changed, and the Android build was not run.
