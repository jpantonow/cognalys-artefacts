# Use the selected HMAC algorithm for TOTP keys

Label the TOTP key with the selected HMAC algorithm instead of `RAW`, so providers that check the key algorithm can initialize it. This preserves the existing algorithm choices and generated codes, including SHA-1 for compatibility with services that require it.

The debug build passed.
