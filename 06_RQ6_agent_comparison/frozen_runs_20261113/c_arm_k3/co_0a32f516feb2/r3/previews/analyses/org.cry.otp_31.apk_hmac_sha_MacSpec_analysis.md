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

Mac.getInstance receives HmacSHA1 in the selected SHA-1 mode, which MacSpec excludes. The joint SecretKeySpec finding is also confirmed: its constructor receives RAW, outside that rule's allow-list. The SHA-1 MAC finding is left unchanged to preserve the selected TOTP mode; the key-label finding can be addressed separately for review. [C1, C2, SPEC-001, SPEC-002, SRC-001]

## Confirmed facts

- HmacSHA1 reached the governed Mac call in one measured application run.
- The joint finding's RAW value is the SecretKeySpec constructor's algorithm argument in the supplied source, not a getFormat call.
- The supplied TOTP test asserts expected outputs for shaType values 0, 1 and 2; the evidence does not report a test execution.
- Java SE documentation lists HmacSHA1 as a supported Mac algorithm, while the supplied MacSpec excludes it.

## Unsupported hypotheses

None reported.

## Missing evidence

- How were the user-supplied TOTP seeds generated or prepared before entry into the app?
- What concrete facts satisfy the rule's abstract key-material, generated-key and encrypted-output predicates?
- How is the SecretKeySpec rule's length condition interpreted for its two-argument constructor?
- Which external verifier, if any, consumes these OTPs, and which algorithms does it require?

## Predicate assessment

### `The algorithm passed to Mac.getInstance is in the MacSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The shaType == 0 branch passes HmacSHA1, which the rule excludes. A runtime measurement also observed HmacSHA1 at the governed call. The other source branches select HmacSHA256 and HmacSHA512.

### `The Mac lifecycle follows Get, Init, then doFinal with input on the same object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. On the successful path, the method obtains a Mac, initializes that object and calls doFinal(text) on it; this is the rule's g1, i1, f2 sequence.

### `The key passed to Mac.init satisfies generatedKey[key,_].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-001, SPEC-002. The key is constructed with SecretKeySpec from bytes converted from the caller's seed. The supplied evidence does not establish the required abstract key predicate for those inputs; the constructor also uses an algorithm outside its own rule's allow-list.

### `The doFinal output satisfies MacSpec's unencrypted-output requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The rule requires !encrypted[output2,_], but the supplied rule does not define that abstract predicate's operational semantics.

### `The SecretKeySpec constructor's algorithm argument is in the SecretKeySpecSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor receives the literal RAW as its algorithm argument; RAW is not one of the four values in the rule.

### `SecretKeySpec key material satisfies preparedKeyMaterial or randomized.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-008, SPEC-002. The bytes are decoded from a seed string. The app accepts user-entered seeds, but the evidence does not establish how those seeds were generated or prepared.

### `SecretKeySpec key material satisfies neverTypeOf[keyMaterial, java.lang.String].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The constructor receives a newly allocated byte array derived from a string, but the supplied rule does not establish how this abstract predicate treats that provenance.

### `SecretKeySpec key material satisfies length[keyMaterial] >= offset + len.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The two-argument constructor does not bind offset or len in the supplied rule, and the array length depends on the supplied seed.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the existing TOTP algorithm selections and outputs, including SHA-1 profiles.

- HmacSHA1 reached the governed Mac call in one measured application run.
- The joint finding's RAW value is the SecretKeySpec constructor's algorithm argument in the supplied source, not a getFormat call.
- The supplied TOTP test asserts expected outputs for shaType values 0, 1 and 2; the evidence does not report a test execution.
- Java SE documentation lists HmacSHA1 as a supported Mac algorithm, while the supplied MacSpec excludes it.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4

**Strategy:** Preserve the existing TOTP algorithm selections and outputs, including SHA-1 profiles.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Mac.html) — Describes Mac and documents HmacSHA1 and HmacSHA256 support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Documents initialization, data processing, finalization, reset behavior, and output-buffer requirements.
- [primary](https://datatracker.ietf.org/doc/rfc2104/) — Defines HMAC in terms of an underlying hash and discusses key selection and management.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — Announces a transition away from SHA-1 for applying cryptographic protection by December 31, 2030.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/Mac.html) — Documents HmacSHA1 and HmacSHA256 as required Mac algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — Declares javax.crypto.Mac, the getInstance event clauses, and the nine-literal algorithm constraint.
- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/javax/crypto/Mac.html) — `Mac.getInstance(String)` takes a MAC algorithm name.
- [primary](https://www.rfc-editor.org/rfc/rfc6238#appendix-A) — RFC 6238 permits HMAC-SHA-256 and HMAC-SHA-512 alternatives; its example uses a `crypto` string parameter and passes the listed HMAC algorithm names.
- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — `SecretKeySpec.getFormat()` returns `RAW`, distinct from the constructor’s algorithm name.
