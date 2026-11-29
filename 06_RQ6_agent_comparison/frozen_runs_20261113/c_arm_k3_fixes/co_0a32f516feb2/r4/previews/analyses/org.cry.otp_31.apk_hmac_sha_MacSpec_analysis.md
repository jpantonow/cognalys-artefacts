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

Mac.getInstance receives HmacSHA1 on the selected SHA-1 path, outside MacSpec's allowed algorithms (SRC-001, RUN-001; C2). The joint SecretKeySpec finding is also confirmed: the constructor receives RAW, outside its algorithm allow-list (SRC-001, SPEC-002; C3). Preserving SHA-1 while merely changing that key label to HmacSHA1 would still violate the joint allow-list.

## Confirmed facts

- The reported factory, initialization, and finalization calls operate on javax.crypto.Mac.
- A runtime measurement recorded HmacSHA1 at the governed call in one application run.
- The constructor's RAW literal is the algorithm argument; the documented SecretKeySpec format is a distinct property.
- The supplied test source asserts expected TOTP values for shaType values 0, 1, and 2; it does not establish that the tests ran or passed.
- The supplied MacSpec excludes HmacSHA1 even though Java SE documents it as a supported Mac algorithm.

## Unsupported hypotheses

None reported.

## Missing evidence

- What concrete origin and preparation or randomization does each supplied production seed have?
- What predicate-producing evidence applies to the constructed key under the supplied rules?
- Which verifier, if any, consumes the generated OTP, and which TOTP algorithms and parameters does it require?
- Which provider is selected at runtime, and does initialization succeed for the supplied key and algorithm?
- How should the SecretKeySpec rule's unbound offset and len variables be interpreted for its two-argument constructor?

## Predicate assessment

### `Mac.getInstance receives an algorithm in the MacSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The shaType == 0 branch passes HmacSHA1, which the rule excludes. A runtime measurement also recorded HmacSHA1 at the governed call. The other source branches use HmacSHA256 and HmacSHA512, which the rule permits.

### `The same Mac instance follows acquisition, initialization, and one-argument finalization in the required order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. On a path reaching finalization, the method acquires hmac, initializes it with macKey, and calls doFinal(text) on that instance. This matches Get, Init, FinalWU.

### `The key passed to Mac.init satisfies generatedKey[key, _].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-001, SPEC-002. The key is constructed from bytes decoded from a supplied key string. The evidence does not establish the required abstract predicate for that material; the SecretKeySpec rule's key predicate is conditional on its own requirements.

### `The output of doFinal(text) satisfies the MacSpec requirement !encrypted[output2, _].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The rule does not define the operational meaning of this abstract predicate, and the supplied source does not establish it.

### `The SecretKeySpec constructor receives a key algorithm in the SecretKeySpecSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor receives the literal RAW as its algorithm argument, and RAW is not one of the four listed values.

### `The SecretKeySpec key material satisfies preparedKeyMaterial[keyMaterial] or randomized[keyMaterial].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-002. Production key bytes are decoded from a supplied seed. The supplied evidence does not establish how the original seed was generated or prepared.

### `The SecretKeySpec key material satisfies neverTypeOf[keyMaterial, java.lang.String].` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The material supplied to the constructor is the byte array allocated and returned by hexStr2Bytes, rather than a String object. Its contents originate from a String.

### `The SecretKeySpec key material satisfies length[keyMaterial] >= offset + len.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The invoked two-argument constructor does not bind offset or len in the supplied rule, and the key array length depends on the supplied seed.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the user-selected TOTP algorithm and existing seeds. Do not substitute SHA-256 for SHA-1 or mislabel a SHA-1 key merely to satisfy the allow-list.

- A runtime measurement recorded HmacSHA1 at the governed call in one application run.
- The constructor's RAW literal is the algorithm argument; the documented SecretKeySpec format is a distinct property.
- The supplied test source asserts expected TOTP values for shaType values 0, 1, and 2; it does not establish that the tests ran or passed.
- The supplied MacSpec excludes HmacSHA1 even though Java SE documents it as a supported Mac algorithm.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C2, C3, C4, C5

**Strategy:** Preserve the user-selected TOTP algorithm and existing seeds. Do not substitute SHA-256 for SHA-1 or mislabel a SHA-1 key merely to satisfy the allow-list.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Mac.html) — Describes Mac and documents HmacSHA1 and HmacSHA256 support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Documents initialization, data processing, finalization, reset behavior, and output-buffer requirements.
- [primary](https://datatracker.ietf.org/doc/rfc2104/) — Defines HMAC in terms of an underlying hash and discusses key selection and management.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — Announces a transition away from SHA-1 for applying cryptographic protection by December 31, 2030.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/Mac.html) — Documents HmacSHA1 and HmacSHA256 as required Mac algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — Declares javax.crypto.Mac, the getInstance event clauses, and the nine-literal algorithm constraint.
- [official](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/javax/crypto/Mac.html) — Mac.getInstance accepts a String algorithm name.
- [primary](https://www.rfc-editor.org/info/rfc6238/) — TOTP permits HMAC-SHA-256 or HMAC-SHA-512 in place of HOTP’s HMAC-SHA-1. The example uses the Java names HmacSHA1, HmacSHA256, and HmacSHA512.
- [primary](https://www.rfc-editor.org/info/rfc4226/) — HOTP uses HMAC-SHA-1.
- [official](https://docs.oracle.com/en/java/javase/17/docs/specs/security/standard-names.html) — HmacSHA1, HmacSHA256, and HmacSHA512 are Java MAC algorithm names.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — The secret-key algorithm name is distinct from its encoding format; getFormat() returns RAW.
