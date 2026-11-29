# Label TOTP HMAC keys with their HMAC algorithm instead of "RAW"

In `TOTP.hmac_sha` the HMAC key is wrapped in a `SecretKeySpec` labelled "RAW". That is a key format, not an algorithm name. RVSec reported the call. I now pass the HMAC algorithm that `Mac.getInstance` already uses (`HmacSHA1`, `HmacSHA256` or `HmacSHA512`), so the label names the algorithm the key is used with. The key bytes and the HMAC computation are unchanged, so the generated codes should be identical. The existing RFC 6238 test vectors cover all three algorithms, but I did not run them.

For the SHA-256 and SHA-512 options this gives a label RVSec expects. For the SHA-1 option the label is now `HmacSHA1`, which is not in RVSec's list, so I expect that case to still be reported.

I left `Mac.getInstance("HmacSHA1")` alone. RVSec also reported it, but SHA-1 is the hash RFC 6238 builds on, and accounts already enrolled with other services use it. Changing it would produce different codes for those accounts.

The app builds (`build_check` passed). I haven't tried it on a device. Please check whether RVSec accepts the new label.

AI assistance was used for this contribution.
