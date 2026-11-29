# Name the TOTP HMAC key after the MAC algorithm instead of "RAW"

The TOTP code builds its HMAC key with `new SecretKeySpec(keyBytes, "RAW")`. The second argument of `SecretKeySpec` is meant to be the name of the algorithm the key is for (for example `HmacSHA256`). "RAW" names an encoding format, not an algorithm. This change passes the algorithm name that is already used for `Mac.getInstance`, so the key is labelled with the algorithm it is used with.

The generated codes do not change. The HMAC implementations only read the key's bytes and do not check the label on the key. A runtime crypto-API checker reported the "RAW" label, which is how I found it.

This change touches one line in `TOTP.hmac_sha`. I left `HOTP` alone to keep the change small. It has the same pattern and could be changed the same way if you want.

I did not change the default HMAC-SHA1 algorithm. The same checker also flagged SHA-1. RFC 6238 uses SHA-1 by default, and most authenticator setups expect it. Replacing it would produce codes that don't match what servers expect. SHA-256 and SHA-512 remain selectable through the existing option.

Testing: I ran the debug build (`assembleDebug`) and it passed. I did not run the unit tests, including the RFC 6238 test vectors in `TotpTests`, and I did not run the app on a device.

AI use: this contribution is AI-assisted.
