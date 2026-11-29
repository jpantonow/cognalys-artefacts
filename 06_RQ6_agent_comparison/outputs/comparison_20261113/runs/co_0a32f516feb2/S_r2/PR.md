# Name the HMAC algorithm when building the TOTP key

When computing a TOTP code, the key was wrapped in a `SecretKeySpec` labelled `"RAW"`. `"RAW"` is the name of a key encoding, not an algorithm, so the label did not say what the key is used for.

This change labels the key with the HMAC algorithm that is actually being used (`HmacSHA1`, `HmacSHA256` or `HmacSHA512`, the same string already passed to `Mac.getInstance`). It is a one-line change in `TOTP.hmac_sha`.

The generated codes do not change. `Mac.init` only needs a secret key and does not look at the algorithm label, so the output is the same for every hash type.

I left the default of HMAC-SHA1 alone. It is the default for TOTP in RFC 6238 and the one most authenticator apps and services expect, so moving off it would make codes stop matching for existing profiles. The SHA-256 and SHA-512 options are unchanged. I also left the similar `"RAW"` label in `HOTP.java` alone, since it is outside the code path I looked at. It could be changed the same way if you want the two to match.

I built the app with `assembleDebug` and the build passed. I did not run the unit tests, including the existing RFC 6238 test vectors in `TotpTests`, which exercise all three hash types.

This contribution is AI-assisted.
