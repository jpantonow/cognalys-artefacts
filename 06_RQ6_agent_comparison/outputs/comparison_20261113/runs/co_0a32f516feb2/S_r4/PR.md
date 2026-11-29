# Label the TOTP HMAC key with its HMAC algorithm instead of "RAW"

The TOTP code builds its HMAC key with `new SecretKeySpec(keyBytes, "RAW")`. "RAW" describes the encoding of the key, not the algorithm it is used with. The key's algorithm name should be the HMAC algorithm that will use it. This change passes the algorithm name that is already selected (`HmacSHA1`, `HmacSHA256` or `HmacSHA512`) when creating the key.

The generated codes do not change. The JDK and Android HMAC implementations use the key bytes as they are and don't check the label. The key bytes, the HMAC algorithm and the truncation are all untouched.

I deliberately did not change the default HmacSHA1. RFC 6238 and RFC 4226 define it, and authenticator-app secrets and most servers rely on it, so switching it would produce codes that no longer match. The existing RFC 6238 test vectors cover all three hash types. I did not change HOTP, which has the same label but isn't affected by the per-algorithm selection.

Testing: the debug build (`assembleDebug`) succeeds with this change. I did not run the unit tests.

AI use: this contribution is AI-assisted.
