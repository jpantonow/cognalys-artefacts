# No action

HMAC-SHA-1 is supported by the TOTP standard and is needed for accounts configured to use it. Changing the algorithm would produce different codes and break those accounts; SHA-256 and SHA-512 are already supported for accounts configured to use them.

The `RAW` key label identifies the supplied key bytes; the selected HMAC algorithm performs the computation. This use follows the TOTP reference implementation and does not select a weak encryption algorithm.
