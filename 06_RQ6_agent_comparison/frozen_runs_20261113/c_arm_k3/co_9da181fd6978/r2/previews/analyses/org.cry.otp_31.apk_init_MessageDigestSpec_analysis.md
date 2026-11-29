<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `<init>`

**Project:** `org.cry.otp_31.apk`  
**Class:** `org.cry.otp.MD5`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The constructor passes the literal MD5 to java.security.MessageDigest.getInstance, violating the reported SHA-2 algorithm allowlist. The digest contributes to mOTP secret and OTP derivation; the requirements of a particular external verifier are not established. [C1, C2, C3, C5; SPEC-001]

## Confirmed facts

- The target constructor acquires java.security.MessageDigest with the literal MD5.
- MD5 reached the governed factory call during one measured application run.
- The helper is called by Profiles for mOTP secret display and twice by mOTP.gen for secret and OTP derivation.
- The digest is security-relevant in context because it participates in deriving an mOTP secret and one-time-password output; an exploit is not established.
- The mOTP source links to an algorithm description, but the supplied evidence does not establish the requirements of a particular verifier.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which service or peer, if any, verifies the generated mOTP, and what algorithm and output does it require?
- Is there an external or cross-release contract for the displayed derived secret or generated OTP?
- What practical security impact, if any, follows from MD5 in this particular mOTP construction?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The constructor passes the literal "MD5" to java.security.MessageDigest.getInstance. MD5 also reached the governed call in one observed run.

### `On the successful computation path, the factory acquisition is followed by update and then no-argument digest on the acquired MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source has the required structural call order on the same receiver. The acquisition does not satisfy the separate algorithm constraint.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not replace MD5 in the client alone. First identify the mOTP verifier requirements and a compatible transition for existing profiles and enrolled secrets. A coordinated migration may be possible, but the verifier and its migration mechanism are not established.

- The target constructor acquires java.security.MessageDigest with the literal MD5.
- MD5 reached the governed factory call during one measured application run.
- The helper is called by Profiles for mOTP secret display and twice by mOTP.gen for secret and OTP derivation.
- The digest is security-relevant in context because it participates in deriving an mOTP secret and one-time-password output; an exploit is not established.
- The mOTP source links to an algorithm description, but the supplied evidence does not establish the requirements of a particular verifier.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Do not replace MD5 in the client alone. First identify the mOTP verifier requirements and a compatible transition for existing profiles and enrolled secrets. A coordinated migration may be possible, but the verifier and its migration mechanism are not established.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest performs digest computations using an algorithm selected at acquisition.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java 8 requires MD5, SHA-1 and SHA-256 MessageDigest implementations.
- [official](https://docs.oracle.com/en/java/javase/14/docs/api/java.base/java/security/MessageDigest.html) — Java 14 requires SHA-1 and SHA-256 MessageDigest implementations.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5 is a recognized algorithm name, and MD5 and SHA-256 have different digest lengths.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — Standard algorithm names are preferable to provider-specific names.
- [primary](https://www.rfc-editor.org/info/rfc6151/) — MD5 is unacceptable where collision resistance is required.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — SHA-2 is permitted for applications requiring secure hashes.
- [primary](https://www.rfc-editor.org/info/rfc9530/) — HTTP digest fields support algorithm-labelled digests, preferences and multiple digests.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The declared MessageDigest Get event matches one- or two-argument getInstance forms and constrains algorithm to the three literal SHA-2 names.
