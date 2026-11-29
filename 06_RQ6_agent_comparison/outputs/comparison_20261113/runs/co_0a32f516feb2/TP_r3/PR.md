# Use an HMAC algorithm name for TOTP keys

TOTP computes a MAC of the time step using the profile's seed. RVSec reported that its `SecretKeySpec` constructor uses `RAW` as the key algorithm. I changed that name to `HmacSHA256` because of the report; `RAW` describes the key encoding rather than an HMAC algorithm.

The selected MAC and seed bytes stay the same. The project builds, but I haven't checked the change on Android devices or rerun RVSec. This code is derived from RFC 6238, so the change may also belong upstream.

The key is now labeled `HmacSHA256` for every selection; please weigh that choice against labeling it with the selected MAC, and check that the supported Android providers accept it for SHA-1 and SHA-512.
