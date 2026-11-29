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

The selected shaType 0 path supplies HmacSHA1 to Mac.getInstance, outside the reported MacSpec allow-list; it was observed in a run. The joined finding independently reports the literal RAW as the SecretKeySpec algorithm, also outside its allow-list. [C1, C2, SRC-001, SPEC-001, SPEC-002]

## Confirmed facts

- A runtime measurement recorded HmacSHA1 at the governed call in one app run.
- RAW is the SecretKeySpec constructor's algorithm argument; it is not a call to getFormat.
- The test source contains TOTP expected-value assertions for shaType values 0, 1, and 2; the evidence does not report a test execution result.
- The supplied source does not identify a particular external TOTP verifier or establish its algorithm requirements.

## Unsupported hypotheses

None reported.

## Missing evidence

- What is the origin of the seed used in a given production invocation, and does its material satisfy the relevant abstract provenance predicates?
- Does any particular verifier used with this app require HmacSHA1, and which algorithms does it accept?
- How do the supplied abstract output and key predicates apply to these concrete values?

## Predicate assessment

### `The algorithm supplied to Mac.getInstance is in the MacSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SRC-001, SPEC-001. HmacSHA1 reached the governed call in one measured run and is excluded from the rule. The shaType == 0 source branch selects it; the other branches select HmacSHA256 or HmacSHA512.

### `The Mac lifecycle follows acquisition, initialization, and one-argument finalization on the same object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. On the normal path, the acquired hmac object is initialized and then finalized with text, matching Get, Init, FinalWU.

### `The key supplied to Mac.init satisfies generatedKey[key,_].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-001, SPEC-002. The key is constructed from bytes derived from a supplied seed. The evidence does not establish the seed's origin or that this key satisfies the abstract predicate.

### `The Mac output satisfies the rule's not-encrypted precondition.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source shows a MAC result, but the supplied rule does not define the abstract encrypted predicate sufficiently to establish this condition.

### `The SecretKeySpec algorithm argument is in the SecretKeySpecSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor receives the literal RAW, which is not one of the four rule values.

### `The SecretKeySpec key material satisfies preparedKeyMaterial or randomized.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-002. The material is decoded from a seed supplied to TOTP.gen; the origin of that seed and its satisfaction of either predicate are not established.

### `The SecretKeySpec material satisfies the rule's length constraint.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The observed constructor has two arguments, for which the rule does not bind offset and len.

### `The SecretKeySpec material satisfies neverTypeOf[keyMaterial, java.lang.String].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The constructor receives a byte array produced by converting a String; the supplied rule does not establish how the predicate applies to that provenance.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the selectable TOTP algorithms and their outputs. Replacing SHA-1 with SHA-256 would require a coordinated change to verifiers configured for SHA-1.

- A runtime measurement recorded HmacSHA1 at the governed call in one app run.
- RAW is the SecretKeySpec constructor's algorithm argument; it is not a call to getFormat.
- The test source contains TOTP expected-value assertions for shaType values 0, 1, and 2; the evidence does not report a test execution result.
- The supplied source does not identify a particular external TOTP verifier or establish its algorithm requirements.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4

**Strategy:** Preserve the selectable TOTP algorithms and their outputs. Replacing SHA-1 with SHA-256 would require a coordinated change to verifiers configured for SHA-1.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Mac.html) — Describes Mac and documents HmacSHA1 and HmacSHA256 support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Documents initialization, data processing, finalization, reset behavior, and output-buffer requirements.
- [primary](https://datatracker.ietf.org/doc/rfc2104/) — Defines HMAC in terms of an underlying hash and discusses key selection and management.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — Announces a transition away from SHA-1 for applying cryptographic protection by December 31, 2030.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/Mac.html) — Documents HmacSHA1 and HmacSHA256 as required Mac algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — Declares javax.crypto.Mac, the getInstance event clauses, and the nine-literal algorithm constraint.
- [official](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html#jls-7.5.1) — The listed imports alone do not establish a declaration for `crypto`.
- [official](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/javax/crypto/Mac.html) — The one-argument overload takes a String naming a MAC algorithm.
- [primary](https://www.rfc-editor.org/rfc/rfc6238#section-1.2) — TOTP implementations may use HMAC-SHA-256 or HMAC-SHA-512 instead of HOTP’s HMAC-SHA-1.
- [primary](https://www.rfc-editor.org/rfc/rfc6238#appendix-A) — The reference code uses a `String crypto` parameter, examples with `HmacSHA1`, `HmacSHA256`, and `HmacSHA512`, and `RAW` as a `SecretKeySpec` argument.
- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — The constructor’s algorithm parameter names the secret-key algorithm; `getFormat()` returns `RAW` as the encoding format.
