# No maintainer action needed

HMAC-SHA1 is part of the TOTP algorithm described in [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238#section-1.2). The app lets users select SHA-1, SHA-256, or SHA-512 to match their authentication service. Replacing SHA-1 would change the generated codes and break authentication for services expecting it. SHA-1 collision attacks alone do not establish a weakness in this keyed HMAC use.

The `"RAW"` value is a generic algorithm label attached to the supplied secret bytes, as in the [RFC reference implementation](https://www.rfc-editor.org/rfc/rfc6238#appendix-A). The MAC algorithm is selected separately and initialized with those bytes; this label does not disable HMAC or change its hash function. These reports do not demonstrate a security or compatibility defect, so no source change or issue is warranted.
