<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hmac_sha`

**Project:** `org.cry.otp_31.apk`  
**Class:** `org.cry.otp.TOTP`  
**Specification:** `MacSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of HmacSHA256,HmacSHA384,HmacSHA512,HmacPBESHA1,PBEWithHmacSHA1,PBEWithHmacSHA224,PBEWithHmacSHA256,PBEWithHmacSHA384,PBEWithHmacSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found HmacSHA1

## Confirmed cause

The SHA-1 branch passes HmacSHA1 to Mac.getInstance, outside the reported MacSpec allow-list (C1, C2). The same method constructs SecretKeySpec with RAW, outside the joint rule's algorithm allow-list; RAW denotes the encoding format rather than the HMAC algorithm (SRC-001, SPEC-002, WEB-011).

## Confirmed facts

- A runtime measurement recorded HmacSHA1 at the governed Mac call in one application run.
- The source selects HmacSHA1 for shaType 0, HmacSHA256 for 1, and HmacSHA512 otherwise.
- The test source asserts TOTP results for all three shaType branches; the supplied evidence does not report test execution results.
- Profile setup accepts a TOTP seed and stores the resulting seed in the profile database and preferences.
- Java API support for HmacSHA1 is distinct from its exclusion by the supplied MacSpec rule.

## Unsupported hypotheses

None reported.

## Missing evidence

- How are the TOTP secrets supplied to the app generated or prepared in actual use?
- What evidence establishes the abstract generatedKey and !encrypted predicates for these values?
- Which external verifier, if any, consumes a generated OTP, and which HMAC algorithms does it require?
- Which provider is selected in actual use, and does initialization succeed for the supplied key and algorithm?

## Predicate assessment

### `Every algorithm passed to Mac.getInstance is in the MacSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SRC-001, SPEC-001. HmacSHA1 reached the governed call in one measured run and is outside the rule's list. The source selects it when shaType is 0; the other branches select HmacSHA256 or HmacSHA512.

### `The Mac is obtained, initialized, and finalized in the order required by MacSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. On the normal path, the same Mac instance is obtained with the one-argument factory, initialized, and finalized with the byte-array input overload.

### `The key passed to Mac.init satisfies generatedKey[key,_].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002. The key is constructed by SecretKeySpec, whose rule declares a generatedKey output, but its own algorithm constraint is violated and the supplied evidence does not establish the required predicate for this key.

### `The output of Mac.doFinal(byte[]) satisfies !encrypted[output2,_].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification does not define the operational meaning of the abstract encrypted predicate, and the supplied evidence does not establish it for this output.

### `The SecretKeySpec constructor's algorithm argument is in the SecretKeySpecSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor receives the literal RAW, which is not one of the rule's four algorithm values. RAW is supplied as the algorithm argument, not as a call to getFormat().

### `The SecretKeySpec key material is prepared or randomized.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-002. The bytes are decoded from the caller's key string; the supplied evidence does not establish the origin or preparation of all such keys.

### `The SecretKeySpec key material satisfies neverTypeOf[keyMaterial, java.lang.String].` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The constructor receives keyBytes, a byte array produced by hexStr2Bytes, rather than a String object.

### `The SecretKeySpec key material satisfies length[keyMaterial] >= offset + len.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor is used, but the rule does not bind offset and len for that constructor.

### `The SecretKeySpec lifecycle contains one governed constructor event.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The reviewed method constructs one SecretKeySpec using its two-argument constructor.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain the supported SHA-256 and SHA-512 TOTP choices. Do not silently substitute a different algorithm for an existing SHA-1 profile; require an explicit failure or migration to a matching verifier configuration.

- A runtime measurement recorded HmacSHA1 at the governed Mac call in one application run.
- The source selects HmacSHA1 for shaType 0, HmacSHA256 for 1, and HmacSHA512 otherwise.
- The test source asserts TOTP results for all three shaType branches; the supplied evidence does not report test execution results.
- Java API support for HmacSHA1 is distinct from its exclusion by the supplied MacSpec rule.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C5

**Strategy:** Retain the supported SHA-256 and SHA-512 TOTP choices. Do not silently substitute a different algorithm for an existing SHA-1 profile; require an explicit failure or migration to a matching verifier configuration.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Mac.html) — Describes Mac and documents HmacSHA1 and HmacSHA256 support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Documents initialization, data processing, finalization, reset behavior, and output-buffer requirements.
- [primary](https://datatracker.ietf.org/doc/rfc2104/) — Defines HMAC in terms of an underlying hash and discusses key selection and management.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — Announces a transition away from SHA-1 for applying cryptographic protection by December 31, 2030.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/Mac.html) — Documents HmacSHA1 and HmacSHA256 as required Mac algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — Declares javax.crypto.Mac, the getInstance event clauses, and the nine-literal algorithm constraint.
- [official](https://docs.oracle.com/javase/specs/jls/se7/html/jls-7.html) — The supplied imports alone do not establish where `crypto` is declared or its value.
- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/javax/crypto/Mac.html) — `Mac.getInstance(String)` accepts a MAC algorithm name.
- [primary](https://www.rfc-editor.org/rfc/rfc6238) — TOTP permits HMAC-SHA-256 and HMAC-SHA-512 instead of HOTP’s HMAC-SHA-1. The reference code accepts `crypto` as a String and includes convenience methods for those three algorithms.
- [official](https://docs.oracle.com/en/java/javase/17/docs/specs/security/standard-names.html#mac-algorithms) — The Java names include `HmacSHA1`, `HmacSHA256`, and `HmacSHA512`.
- [official](https://docs.oracle.com/en/java/javase/22/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — The constructor string is the secret-key algorithm name; `getFormat()` returns `RAW` as the encoding format.
