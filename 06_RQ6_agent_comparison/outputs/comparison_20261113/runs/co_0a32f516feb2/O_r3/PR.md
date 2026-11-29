# Use the selected HMAC algorithm for time-based OTP keys

Construct time-based OTP keys with the selected HMAC algorithm name instead of `RAW`. The [Android key API](https://developer.android.com/reference/javax/crypto/spec/SecretKeySpec) expects an algorithm name here; `RAW` describes the encoding of the key bytes.

Keep SHA-1 support for compatibility with services using the [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html) SHA-1 mode. The selected algorithm and generated codes stay the same. Fix the existing test loop to check all six timestamps across SHA-1, SHA-256 and SHA-512, covering all 18 RFC vectors.

Both unit tests pass with `bash ./gradlew :app:testDebugUnitTest --console=plain`. The debug app builds successfully with `/home/antonow/comparison_20261113/bin/build_check` using a temporary writable `ANDROID_USER_HOME` for debug signing.
