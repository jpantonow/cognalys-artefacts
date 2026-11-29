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

Mac.getInstance receives HmacSHA1, which the reported MacSpec constraint excludes. The joint finding is also confirmed: SecretKeySpec receives RAW as its algorithm argument, outside its rule's allow-list. The selected SHA-1 TOTP path must remain available for compatible verifiers. [C1, C2, C3; SPEC-001, SPEC-002, WEB-010]

## Confirmed facts

- One measured application run delivered HmacSHA1 to the governed Mac call.
- TOTP.gen selects HmacSHA1 for shaType 0, HmacSHA256 for shaType 1, and HmacSHA512 otherwise.
- The target constructs SecretKeySpec with RAW as its algorithm argument and uses that key to initialize the Mac.
- The TOTP test source contains expected-value assertions for all three SHA selections, but the supplied evidence does not establish a test execution result.
- Java SE documents HmacSHA1 support, while the supplied MacSpec allow-list excludes that literal.

## Unsupported hypotheses

None reported.

## Missing evidence

- What is the original provenance of each user-provided TOTP seed, and does it satisfy the rule's abstract material predicate?
- How do the supplied abstract generatedKey, encrypted and neverTypeOf predicates apply to this data flow?
- Which external verifier, if any, consumes a generated OTP, and which TOTP algorithms does it require?
- Which provider is selected and does initialization succeed for the actual key on a given device?

## Predicate assessment

### `The algorithm passed to Mac.getInstance is in the MacSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SRC-001, SPEC-001. HmacSHA1 reached the governed call in one measured run and is outside the rule's nine-literal list. The source also selects HmacSHA1 when shaType is 0; the other branches select HmacSHA256 or HmacSHA512.

### `The Mac lifecycle follows Get, Init, then FinalWU.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. On the path reaching finalization, the same Mac variable is obtained with the one-argument factory, initialized, and finalized with the byte-array input. Earlier operations can throw before finalization.

### `The key passed to Mac.init satisfies generatedKey[key,_].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002. The key is constructed with SecretKeySpec, whose rule declares a generatedKey output, but the constructor's algorithm constraint is violated and the supplied rules do not establish whether this key satisfies the abstract predicate.

### `The byte-array finalization output satisfies the MacSpec !encrypted predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The rule requires this abstract predicate but does not define its concrete semantics or establish it for the returned output.

### `The SecretKeySpec constructor algorithm is in the SecretKeySpecSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002, WEB-011. The two-argument constructor receives the literal RAW, which is not among the four algorithm strings in the rule. RAW is supplied as the algorithm argument, not obtained from getFormat().

### `The SecretKeySpec material satisfies preparedKeyMaterial or randomized.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-002. The bytes are converted from the caller's key string. The supplied evidence does not establish the original seed's provenance or the concrete meaning of these abstract predicates.

### `The SecretKeySpec material satisfies neverTypeOf[keyMaterial, java.lang.String].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The constructor receives a byte array produced from a string, but the supplied rule does not establish how this predicate applies to that conversion history.

### `The SecretKeySpec material satisfies length[keyMaterial] >= offset + len.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor does not bind offset and len in the supplied rule, so its length constraint cannot be evaluated from that rule alone.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Preserve all configured TOTP algorithms and seed bytes. Leave the HmacSHA1 Mac finding unchanged because changing it would alter OTPs expected by SHA-1-configured verifiers.

- One measured application run delivered HmacSHA1 to the governed Mac call.
- TOTP.gen selects HmacSHA1 for shaType 0, HmacSHA256 for shaType 1, and HmacSHA512 otherwise.
- The target constructs SecretKeySpec with RAW as its algorithm argument and uses that key to initialize the Mac.
- The TOTP test source contains expected-value assertions for all three SHA selections, but the supplied evidence does not establish a test execution result.
- Java SE documents HmacSHA1 support, while the supplied MacSpec allow-list excludes that literal.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Preserve all configured TOTP algorithms and seed bytes. Leave the HmacSHA1 Mac finding unchanged because changing it would alter OTPs expected by SHA-1-configured verifiers.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Mac.html) — Describes Mac and documents HmacSHA1 and HmacSHA256 support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Documents initialization, data processing, finalization, reset behavior, and output-buffer requirements.
- [primary](https://datatracker.ietf.org/doc/rfc2104/) — Defines HMAC in terms of an underlying hash and discusses key selection and management.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — Announces a transition away from SHA-1 for applying cryptographic protection by December 31, 2030.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/Mac.html) — Documents HmacSHA1 and HmacSHA256 as required Mac algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — Declares javax.crypto.Mac, the getInstance event clauses, and the nine-literal algorithm constraint.
- [official](https://docs.oracle.com/javase/specs/jls/se17/html/jls-7.html#jls-7.5) — Type imports do not by themselves declare the `crypto` expression.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/Mac.html) — `Mac.getInstance(String)` takes the name of a MAC algorithm.
- [primary](https://www.rfc-editor.org/rfc/rfc6238.html#appendix-A) — The example declares `crypto` as a String parameter, selects HmacSHA1, HmacSHA256, and HmacSHA512 in example entry points, and uses `RAW` in a SecretKeySpec constructor.
- [primary](https://www.rfc-editor.org/rfc/rfc6238.html#section-1.2) — TOTP implementations may use HMAC-SHA-256 or HMAC-SHA-512 instead of the HMAC-SHA-1 specified for HOTP.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — The constructor takes a secret-key algorithm name, while getFormat() returns `RAW`.
