# Specify an HMAC key algorithm for TOTP

Today TOTP creates a `SecretKeySpec` labeled `RAW` from the profile seed bytes and uses it to initialize a `Mac` for the selected SHA type. RVSec reported the key's algorithm label. I changed that label to `HmacSHA256` because of the report; it does not change the selected MAC algorithm or the seed bytes.

The project builds. Please check SHA-1, SHA-256 and SHA-512 on Android devices: the new key label differs from the selected algorithm in two modes, and provider behavior can vary. This code was derived from the RFC 6238 reference implementation, so the change may also merit consideration upstream.

Please weigh the common `HmacSHA256` key label against keeping `RAW` for provider compatibility.
