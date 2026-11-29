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

The governed java.security.MessageDigest.getInstance call in the MD5 constructor is passed the literal "MD5", which is outside the MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512.

## Confirmed facts

- The target constructor acquires java.security.MessageDigest with the literal algorithm name "MD5", updates it from the constructor String parameter, and completes the digest with digest().
- The target constructor stores a lowercase hexadecimal encoding of the complete digest result and exposes it through asHex().
- The verified MessageDigest specification allows only SHA-256, SHA-384, and SHA-512 at the constrained factory algorithm argument.
- The runtime detector measurement recorded MD5 as the value reaching the governed call at MD5.java:19 in one application run.
- Changing the target digest output changes values used both for the mOTP profile secret display and for mOTP code derivation.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether mOTP-derived values are externally validated, transmitted, or governed by a compatibility contract.
- Whether existing users or earlier application releases rely on the exact MD5-derived displayed secret or generated mOTP code.
- Whether the target digest has a security purpose rather than solely an internal display or runtime-derived purpose.
- Which provider configuration is used in deployment and which allow-listed MessageDigest algorithms it supports.

## Predicate assessment

### `The governed MessageDigest acquisition resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target imports java.security.MessageDigest and invokes MessageDigest.getInstance; the specification governs exactly java.security.MessageDigest.

### `The selected MessageDigest algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The governed factory call uses the literal "MD5", which is outside the specification allow-list. A runtime measurement also recorded MD5 reaching the governed call in one run.

### `The MessageDigest computation follows the modeled Get, Update, then digest() order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Within the constructor, the same local MessageDigest instance is acquired, updated with string.getBytes(), and completed with the zero-argument digest() call in that order. This matches the specification's update-then-digest branch.

### `The digest-derived values do not need to retain the existing MD5 representation for an external or prior-release contract.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied source establishes UI display and mOTP derivation consumers, but does not establish whether users or another system validate these values against an external, persisted, or cross-release MD5-based contract.

### `The digest usage has a classified security or non-security purpose.` — unknown (the evidence does not decide)

Evidence IDs: . The digest participates in a value labeled as an mOTP secret and in a generated mOTP code, but the evidence does not establish an authentication verifier, adversarial security boundary, or a non-security-only purpose.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use a correctly named SHA-256 digest implementation and migrate the identified direct constructor callers rather than making the MD5-named implementation compute SHA-256. Preserve the constructor/asHex-facing derivation roles used by Profiles and mOTP, without introducing a persisted or transmitted digest representation. The changed digest-derived display and mOTP values require compatibility review before publication.

- The target constructor acquires java.security.MessageDigest with the literal algorithm name "MD5", updates it from the constructor String parameter, and completes the digest with digest().
- The verified MessageDigest specification allows only SHA-256, SHA-384, and SHA-512 at the constrained factory algorithm argument.
- The runtime detector measurement recorded MD5 as the value reaching the governed call at MD5.java:19 in one application run.
- Changing the target digest output changes values used both for the mOTP profile secret display and for mOTP code derivation.
- The supplied sources do not establish that the mOTP-derived values are accepted or compared by an external system.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Use a correctly named SHA-256 digest implementation and migrate the identified direct constructor callers rather than making the MD5-named implementation compute SHA-256. Preserve the constructor/asHex-facing derivation roles used by Profiles and mOTP, without introducing a persisted or transmitted digest representation. The changed digest-derived display and mOTP values require compatibility review before publication.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; callers obtain an instance, update it or use `digest(byte[])`, and complete it with `digest`. Provider availability affects `getInstance`; SHA-256 and SHA-384 are required platform algorithms while SHA-512 is not stated as universally required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented output sizes of 128, 256, 384, and 512 bits, respectively.
- [official](https://docs.oracle.com/en/java/javase/25/security/security-developer-guide.pdf) — Use standard algorithm names because provider aliases may differ; algorithm choice should be based on current guidance and task appropriateness.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle JDK 25 documents MD5, SHA-256, SHA-384, and SHA-512 among SUN-provider `MessageDigest` algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped as `SPEC java.security.MessageDigest`; it models specified `getInstance`, `update`, and `digest` patterns and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — NIST SP 800-131A Rev. 2 identifies SHA-2-family hash functions, including SHA-256, SHA-384, and SHA-512, as acceptable for hash-function applications within its stated guidance.
- [official](https://www.rfc-editor.org/rfc/rfc1321.html) — RFC 1321 specifies MD5 as an algorithm that takes an arbitrary-length message and produces a 128-bit message digest.
