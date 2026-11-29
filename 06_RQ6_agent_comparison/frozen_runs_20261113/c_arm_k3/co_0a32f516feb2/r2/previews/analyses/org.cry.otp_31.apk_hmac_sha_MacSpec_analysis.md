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

The measured HmacSHA1 argument is outside the MacSpec allow-list, and the joint SecretKeySpec construction passes the disallowed literal RAW as its algorithm name. The SHA-1 Mac path must remain for selectable TOTP profiles; the proposed repair addresses the key-label finding only. [C1, C2, C3, C4; RUN-001, SRC-001, SPEC-001, SPEC-002]

## Confirmed facts

- A runtime measurement recorded HmacSHA1 at the governed Mac call in one run.
- The source independently contains a shaType 0 branch that supplies HmacSHA1 to hmac_sha.
- The joint SecretKeySpec finding concerns the literal RAW supplied as the constructor's algorithm name.
- The supplied tests check expected TOTP values for all three source algorithm-selection branches, but do not identify a real verifier that requires one of them.
- The identified rule violations alone establish neither an exploitable vulnerability nor a specific provider's behavior.

## Unsupported hypotheses

None reported.

## Missing evidence

- How were the seeds supplied for actual TOTP profiles originally generated or prepared?
- Does a specific OTP verifier used with these profiles require HmacSHA1?
- How do the supplied rule's abstract output and key predicates apply to these actual values, and how is the length constraint bound for the two-argument constructor?

## Predicate assessment

### `Every algorithm passed to Mac.getInstance is in the MacSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SRC-001, SPEC-001. HmacSHA1 reached the call in one measured run and is absent from the rule's list. The source also passes HmacSHA1 when shaType is 0; the other branches select HmacSHA256 or HmacSHA512.

### `The Mac lifecycle follows acquisition, initialization, and finalization in the required order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. On the successful path, the same Mac is obtained with the one-argument factory, initialized, and finalized with the input byte array.

### `The key supplied to Mac.init satisfies generatedKey[key,_].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002. The key is constructed from bytes derived from the caller's seed. The supplied evidence does not establish the required abstract key predicate for those bytes and this construction.

### `The output of doFinal satisfies MacSpec's unencrypted-output predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The supplied evidence does not establish the abstract predicate on the returned output.

### `The SecretKeySpec algorithm argument is in the SecretKeySpecSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The constructor's algorithm argument is the literal RAW, which is not among the four rule values. This is the algorithm argument, not a call to getFormat().

### `The SecretKeySpec key material is prepared or randomized.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-002. The bytes are decoded from a seed supplied to TOTP.gen; the supplied evidence does not establish the seed's original preparation or randomness.

### `The SecretKeySpec material satisfies neverTypeOf[keyMaterial, java.lang.String].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The constructor receives a byte array produced by converting a String. The supplied rule context does not establish how the predicate applies to that conversion.

### `The SecretKeySpec material satisfies length[keyMaterial] >= offset + len.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor does not bind offset and len in the supplied rule, so their application to this call is unresolved.

### `SecretKeySpec construction follows the rule's single-constructor-event order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The method contains one governed two-argument construction for the key.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep the selectable HmacSHA1 TOTP path and its outputs unchanged. For the joint finding, use matching permitted key labels for SHA-256 and SHA-512; a permitted HmacSHA256 key label on the SHA-1 path requires provider and compatibility validation before publication.

- A runtime measurement recorded HmacSHA1 at the governed Mac call in one run.
- The source independently contains a shaType 0 branch that supplies HmacSHA1 to hmac_sha.
- The joint SecretKeySpec finding concerns the literal RAW supplied as the constructor's algorithm name.
- The supplied tests check expected TOTP values for all three source algorithm-selection branches, but do not identify a real verifier that requires one of them.
- The identified rule violations alone establish neither an exploitable vulnerability nor a specific provider's behavior.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Keep the selectable HmacSHA1 TOTP path and its outputs unchanged. For the joint finding, use matching permitted key labels for SHA-256 and SHA-512; a permitted HmacSHA256 key label on the SHA-1 path requires provider and compatibility validation before publication.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Mac.html) — Describes Mac and documents HmacSHA1 and HmacSHA256 support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Documents initialization, data processing, finalization, reset behavior, and output-buffer requirements.
- [primary](https://datatracker.ietf.org/doc/rfc2104/) — Defines HMAC in terms of an underlying hash and discusses key selection and management.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — Announces a transition away from SHA-1 for applying cryptographic protection by December 31, 2030.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/Mac.html) — Documents HmacSHA1 and HmacSHA256 as required Mac algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — Declares javax.crypto.Mac, the getInstance event clauses, and the nine-literal algorithm constraint.
- [official](https://docs.oracle.com/javase/specs/jls/se17/html/jls-7.html#jls-7.5) — The supplied type imports do not establish what `crypto` denotes.
- [official](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/javax/crypto/Mac.html) — The one-argument method accepts an algorithm-name String.
- [official](https://www.rfc-editor.org/rfc/rfc6238.html) — TOTP builds on HOTP and permits HMAC-SHA-256 or HMAC-SHA-512 instead of HOTP's HMAC-SHA-1.
- [official](https://www.rfc-editor.org/rfc/rfc6238.html#appendix-A) — The example declares `crypto` as a String parameter and includes convenience methods supplying HMAC algorithm names.
- [official](https://www.rfc-editor.org/rfc/rfc4226.html) — HOTP uses HMAC-SHA-1.
