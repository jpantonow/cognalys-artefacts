# Name the HMAC algorithm in the TOTP SecretKeySpec

In `TOTP.hmac_sha` the secret is wrapped in a `SecretKeySpec` with the algorithm name "RAW", then used to initialise a `Mac` that computes the HMAC of the time counter. RVSec reported that "RAW" is not an algorithm name it expects for this key. The Java docs say that argument is the name of the algorithm the key is associated with, so I now pass the same `crypto` string given to `Mac.getInstance` (HmacSHA1, HmacSHA256 or HmacSHA512). The key bytes and the HMAC are unchanged, so the RFC 6238 vectors in `TotpTests` should still match (I did not run the tests).

I left `Mac.getInstance("HmacSHA1")` alone. SHA-1 is one of the three choices in the SHA type spinner, and RFC 6238 builds on HMAC-SHA-1, so services that issued SHA-1 secrets need it. RVSec will probably still report that call, and it will probably still list SHA-1 as an unexpected key algorithm name.

`HOTP.java` has the same "RAW" pattern but was not reported, so I did not touch it.

The project builds (`build_check` passed). I did not run it on a device.
