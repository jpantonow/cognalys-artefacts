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

Mac.getInstance receives HmacSHA1, which is outside MacSpec's allowed algorithms (C1; SRC-001, SPEC-001). The joint finding is also confirmed: SecretKeySpec receives the literal RAW, outside its rule's algorithm allow-list (C2; SRC-001, SPEC-002).

## Confirmed facts

- A runtime measurement recorded HmacSHA1 at the governed MAC call in one run.
- The reviewed method constructs SecretKeySpec with RAW as its algorithm argument; RAW is separately documented as a key encoding format.
- The test source supplies fixed seed vectors and expected TOTP values for SHA-1, SHA-256 and SHA-512 paths; it does not establish that the tests passed.

## Unsupported hypotheses

None reported.

## Missing evidence

- How were the production TOTP seeds generated or prepared before entry into the app?
- Which provider is selected at runtime, and does it accept the constructed key for each requested MAC algorithm?
- Which external verifier, if any, receives a generated OTP, and which HMAC variant does it require?
- How should the SecretKeySpec rule's unbound offset and len variables be interpreted for its two-argument constructor?

## Predicate assessment

### `The algorithm passed to Mac.getInstance is in the MacSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SRC-001, SPEC-001. HmacSHA1 reached the governed call in one measured run and is excluded by the rule. The source also selects it when shaType is 0; the other branches select allowed HmacSHA256 or HmacSHA512.

### `A completed Mac lifecycle follows acquisition, initialization and doFinal(byte[]) on the same instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method obtains hmac, initializes it and returns hmac.doFinal(text), in that order.

### `The key passed to Mac.init satisfies generatedKey[key,_].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002. The key is constructed from decoded caller-supplied material. The supplied evidence does not establish the provenance of that material or the required abstract predicate for the resulting key.

### `The output of doFinal(byte[]) satisfies the rule's unencrypted-output requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The rule states an abstract !encrypted predicate, but the supplied evidence does not establish its concrete satisfaction.

### `The SecretKeySpec algorithm argument is in the SecretKeySpecSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor receives the literal RAW, which is not one of the four algorithm values in the rule.

### `The SecretKeySpec key material satisfies preparedKeyMaterial or randomized.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-002. Production key bytes are decoded from a caller-provided seed. Their original preparation or random generation is not established by the supplied source.

### `The SecretKeySpec key material is never of type java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The constructor receives a byte array produced by hexStr2Bytes. Its upstream representation is a String, but the constructor argument itself is a byte array.

### `The SecretKeySpec key-material length satisfies the rule's offset-and-length condition.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor is used, and the supplied rule does not explain how offset and len are bound for that event.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the user-selected TOTP algorithm and its output. No rule-compliant replacement is established for the SHA-1 path without changing that behavior or using a mismatched key-algorithm label.

- A runtime measurement recorded HmacSHA1 at the governed MAC call in one run.
- The reviewed method constructs SecretKeySpec with RAW as its algorithm argument; RAW is separately documented as a key encoding format.
- The test source supplies fixed seed vectors and expected TOTP values for SHA-1, SHA-256 and SHA-512 paths; it does not establish that the tests passed.
- The supplied evidence does not establish an exploitable impact or a particular peer's compatibility requirements.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4

**Strategy:** Preserve the user-selected TOTP algorithm and its output. No rule-compliant replacement is established for the SHA-1 path without changing that behavior or using a mismatched key-algorithm label.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Mac.html) — Describes Mac and documents HmacSHA1 and HmacSHA256 support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Documents initialization, data processing, finalization, reset behavior, and output-buffer requirements.
- [primary](https://datatracker.ietf.org/doc/rfc2104/) — Defines HMAC in terms of an underlying hash and discusses key selection and management.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — Announces a transition away from SHA-1 for applying cryptographic protection by December 31, 2030.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/Mac.html) — Documents HmacSHA1 and HmacSHA256 as required Mac algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — Declares javax.crypto.Mac, the getInstance event clauses, and the nine-literal algorithm constraint.
- [official](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.5.1) — A single-type import imports a type by its simple name; the supplied imports do not establish the declaration of `crypto`.
- [official](https://www.rfc-editor.org/rfc/rfc6238.html) — TOTP builds on HOTP's HMAC-SHA-1 computation and may instead use HMAC-SHA-256 or HMAC-SHA-512.
- [official](https://www.rfc-editor.org/rfc/inline-errata/rfc6238.html) — The reference implementation has a String `crypto` parameter, uses the named HMAC variants in convenience methods, and passes `RAW` to a `SecretKeySpec` constructor.
- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — The `SecretKeySpec` constructor's String parameter is the name of the secret-key algorithm.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/SecretKey.html) — `RAW` is a documented standard secret-key encoding format.
