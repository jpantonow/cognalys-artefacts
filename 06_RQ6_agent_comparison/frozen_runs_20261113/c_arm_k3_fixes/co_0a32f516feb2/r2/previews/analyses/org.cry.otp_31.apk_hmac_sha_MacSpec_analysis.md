<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hmac_sha`

**Project:** `org.cry.otp_31.apk`  
**Class:** `org.cry.otp.TOTP`  
**Specification:** `MacSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of HmacSHA256,HmacSHA384,HmacSHA512,HmacPBESHA1,PBEWithHmacSHA1,PBEWithHmacSHA224,PBEWithHmacSHA256,PBEWithHmacSHA384,PBEWithHmacSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found HmacSHA1

## Confirmed cause

Mac.getInstance receives HmacSHA1, outside MacSpec's allow-list. The same path constructs SecretKeySpec with RAW as its algorithm, outside the joint rule's allow-list. Preserving the selected SHA-1 TOTP behavior prevents replacing the MAC algorithm, while the joint rule also excludes the matching HmacSHA1 key label. [RUN-001, SRC-001, SPEC-001, SPEC-002]

## Confirmed facts

- A runtime measurement recorded HmacSHA1 at the governed call in one application run.
- The target constructs SecretKeySpec with RAW as its algorithm argument and uses the resulting key to initialize the Mac.
- The existing TOTP test source contains expected values for calls using shaType 0, 1, and 2; the supplied source does not establish that the tests were run or passed.
- HmacSHA1 is documented as a supported Java SE Mac algorithm but is outside the supplied MacSpec allow-list.
- Home attaches the TOTP generation listener when the active profile type is TOTP; the listener uses the selected SHA spinner position.

## Unsupported hypotheses

None reported.

## Missing evidence

- What is the original provenance of the user-supplied TOTP seed in a particular invocation?
- Does the constructed key satisfy MacSpec's generatedKey predicate, and does the output satisfy its unencrypted predicate?
- Which external verifier, if any, receives a generated OTP, and what algorithm does that verifier require?
- Which provider is selected and does initialization succeed for a particular runtime invocation?

## Predicate assessment

### `The algorithm passed to Mac.getInstance is in the MacSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SRC-001, SPEC-001. The measured value was HmacSHA1, which is excluded from the rule. The source selects it when shaType is 0; other branches select permitted HmacSHA256 or HmacSHA512.

### `On a successful call, the same Mac is obtained, initialized, and finalized with an input array in the required order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source calls the one-argument getInstance, init, and doFinal overloads in that order on the same Mac object. The rule permits finalization with input immediately after initialization.

### `The key supplied to Mac.init satisfies generatedKey[key,_].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002. The key is constructed with SecretKeySpec, whose rule declares a generatedKey output, but its algorithm constraint is violated and the material provenance is unresolved. The supplied rules do not settle whether the required abstract predicate holds here.

### `The doFinal output satisfies the rule's unencrypted-output predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The rule requires !encrypted[output2,_], but the supplied evidence does not define or establish that abstract predicate for this output.

### `The SecretKeySpec algorithm argument is in the SecretKeySpecSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002, WEB-012. The constructor receives the literal RAW, which is not one of the four rule values. RAW is the algorithm argument here, not a getFormat call.

### `SecretKeySpec key material is prepared or randomized.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-002. The application converts a supplied seed string to bytes, but the supplied evidence does not establish the seed's original provenance or the applicable abstract predicate for every invocation.

### `The SecretKeySpec key-material array is never of type java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The material passed to the constructor is a byte array created by hexStr2Bytes, even though the array is derived from a string.

### `The SecretKeySpec key-material length satisfies the rule's offset-and-length constraint.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor is used, and the supplied rule does not bind offset and len for that event.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the user-selected TOTP algorithm, including SHA-1. No compliant, provider-independent replacement for the reported SHA-1 key construction is established.

- A runtime measurement recorded HmacSHA1 at the governed call in one application run.
- The target constructs SecretKeySpec with RAW as its algorithm argument and uses the resulting key to initialize the Mac.
- The existing TOTP test source contains expected values for calls using shaType 0, 1, and 2; the supplied source does not establish that the tests were run or passed.
- Home attaches the TOTP generation listener when the active profile type is TOTP; the listener uses the selected SHA spinner position.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C5

**Strategy:** Preserve the user-selected TOTP algorithm, including SHA-1. No compliant, provider-independent replacement for the reported SHA-1 key construction is established.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Mac.html) — Describes Mac and documents HmacSHA1 and HmacSHA256 support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Documents initialization, data processing, finalization, reset behavior, and output-buffer requirements.
- [primary](https://datatracker.ietf.org/doc/rfc2104/) — Defines HMAC in terms of an underlying hash and discusses key selection and management.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — Announces a transition away from SHA-1 for applying cryptographic protection by December 31, 2030.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/Mac.html) — Documents HmacSHA1 and HmacSHA256 as required Mac algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — Declares javax.crypto.Mac, the getInstance event clauses, and the nine-literal algorithm constraint.
- [official](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.5) — The supplied single-type imports do not identify a declaration for `crypto`.
- [official](https://docs.oracle.com/en/java/javase/22/docs/api/java.base/javax/crypto/Mac.html) — `Mac.getInstance(String)` takes an algorithm-name string.
- [official](https://www.rfc-editor.org/rfc/rfc6238.html#section-1.2) — RFC 6238 permits HMAC-SHA-256 and HMAC-SHA-512 in place of HMAC-SHA-1.
- [official](https://www.rfc-editor.org/rfc/rfc4226.html#section-5.2) — The RFC 4226 HOTP construction uses HMAC-SHA-1.
- [official](https://www.rfc-editor.org/rfc/rfc6238.html#appendix-A) — The sample has a `String crypto` parameter, uses the three listed HMAC names in convenience methods, and passes `RAW` to `SecretKeySpec`.
- [official](https://docs.oracle.com/en/java/javase/22/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — The constructor’s second argument names the secret-key algorithm, while `getFormat()` returns the encoding-format string `RAW`.
