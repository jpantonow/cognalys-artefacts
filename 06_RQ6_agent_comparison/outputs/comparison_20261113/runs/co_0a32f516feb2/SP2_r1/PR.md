# Name the HMAC algorithm on the TOTP key

While reviewing `TOTP.hmac_sha`, I saw that it builds the HMAC key with `new SecretKeySpec(keyBytes, "RAW")`, using the decoded seed bytes. RVSec, a runtime checker for Java crypto API use, reported the `"RAW"` algorithm name on that call. "RAW" is the name of a key encoding (what `getFormat()` returns), not a secret-key algorithm, so the key was tagged with a name that says nothing about its use.

The change passes the `crypto` string (`HmacSHA1`, `HmacSHA256` or `HmacSHA512`) instead, so the key carries the same algorithm name as the `Mac` it is given to. The key bytes and the `Mac` setup are unchanged, so the generated codes should be identical. I haven't added a test, because this is a plain value swap and the existing RFC 6238 vectors in `TotpTests` already cover the output.

The project builds with `build_check` (debug APK). I did not run the unit tests or try it on a device.

The same report also flagged `HmacSHA1` on `Mac.getInstance`. I left that alone. SHA-1 is the RFC 6238 default and the first choice in the SHA type spinner, so removing it would break existing profiles. That report is therefore still open. I also left the identical `"RAW"` in `HOTP.java`, which wasn't reported. Say if you want it changed too.
