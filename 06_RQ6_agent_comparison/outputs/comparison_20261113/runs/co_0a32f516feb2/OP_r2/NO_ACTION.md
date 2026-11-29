Reason: an external contract prevents the correction

Confirmed: RVSec's reported argument values occur on the platform APIs: `TOTP.gen` selects `HmacSHA1`, and `TOTP.hmac_sha` passes it to `Mac.getInstance` and constructs `SecretKeySpec` with `RAW` (`app/src/main/java/org/cry/otp/TOTP.java:45`, `:46`, `:92`). Both values are outside RVSec's reported lists.

Confirmed: SHA-1 is an explicit user choice (`app/src/main/res/values/arrays.xml:14`; `app/src/main/java/org/cry/otp/Home.java:99`). [RFC 6238 sections 1.2 and 4.2](https://www.rfc-editor.org/rfc/rfc6238.html#section-1.2) define the SHA-1 TOTP computation, with SHA-256 and SHA-512 as alternatives; its Appendix A uses the same `RAW` constructor. The repository tests expect the published SHA-1 output (`app/src/test/java/TotpTests.java:31`, `:40`).

Inferred: replacing the MAC algorithm would change the user's selected computation and lose compatibility with SHA-1 verifiers. Changing only the key label to the matching `HmacSHA1` still falls outside the [published key-algorithm constraint](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl). Labeling it as a different algorithm would misdescribe its use: [SecretKeySpec documents that argument as the key's algorithm](https://developer.android.com/reference/javax/crypto/spec/SecretKeySpec), rather than its encoding.

Unknown: security impact, verifier configuration and the seed's original entropy remain unsettled: the app reads a user-entered seed and displays or copies the OTP (`app/src/main/java/org/cry/otp/ProfileSetup.java:153`; `app/src/main/java/org/cry/otp/Home.java:104`, `:107`). I left production code unchanged and did not run a build or tests.
