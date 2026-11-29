# Label TOTP keys with the selected HMAC algorithm

Today TOTP uses `Mac` to authenticate the time counter with the profile's secret and constructs a `SecretKeySpec` labeled `RAW`. RVSec reported that key label and the SHA-1 `Mac` choice. I changed the key label to the selected HMAC algorithm: `RAW` describes the key's encoding, while the constructor expects an algorithm name. The SHA-256 and SHA-512 choices now use their matching key labels.

I kept SHA-1 for services that expect it; RVSec may still report both calls when SHA-1 is selected. The TOTP implementation was derived from RFC 6238, so this change may also be relevant upstream. The debug build passed; please check the key labels on Android devices and rerun RVSec for all three choices.
