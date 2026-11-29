# Label TOTP keys with their selected HMAC algorithm

TOTP uses the saved seed and time counter to generate a code. RVSec reported that the Java `SecretKeySpec` constructor labels the seed bytes as `RAW`, which is an encoding format rather than the key's HMAC algorithm. I changed the label to match the selected HMAC algorithm.

SHA-1 remains available for services that use it; RVSec can still flag that selection. The project builds and the existing unit tests pass. Please check the three choices on Android devices and rerun RVSec; provider behaviour and its result were not checked here. This code was derived from RFC 6238, so the change may also be relevant upstream.
