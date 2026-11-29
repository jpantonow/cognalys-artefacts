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

The constructor calls MessageDigest.getInstance("MD5"), outside the reported SHA-2 allowlist; MD5 was also observed at runtime (C1, C2; SRC-001, SPEC-001, RUN-001). The subsequent update-before-digest sequence is separately satisfied.

## Confirmed facts

- The reported constructor uses java.security.MessageDigest.getInstance("MD5").
- The governed call received MD5 during one measured application run.
- The constructor is used both to derive a displayed mOTP secret and twice within mOTP generation.
- The mOTP path uses a seed, a PIN, and time-derived data to generate an OTP; the evidence does not establish a particular exploit.
- The supplied rename assessment reports hard blockers for renaming the MD5 type.

## Unsupported hypotheses

None reported.

## Missing evidence

- What verifier, if any, consumes the displayed secret or generated OTP, and what derivation and output format does it require?
- Would a client-only algorithm change preserve compatibility with the actual verifier or enrollment process?
- What concrete security impact, if any, follows from this MD5 use in the deployed application?

## Predicate assessment

### `The MessageDigest factory algorithm is SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The constructor passes the literal MD5. A runtime measurement also recorded MD5 at the governed call in one run.

### `After acquisition, an update precedes the no-argument digest call on the same MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. On the successful acquisition path, the source calls update and then digest on md. The separately assessed algorithm constraint is not satisfied.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** A SHA-256 candidate requires coordinated agreement on enrollment and OTP verification; do not assume a client-only change is interoperable. Add a correctly named helper rather than changing what the MD5-named type computes, and switch its callers.

- The reported constructor uses java.security.MessageDigest.getInstance("MD5").
- The governed call received MD5 during one measured application run.
- The constructor is used both to derive a displayed mOTP secret and twice within mOTP generation.
- The mOTP path uses a seed, a PIN, and time-derived data to generate an OTP; the evidence does not establish a particular exploit.
- The supplied rename assessment reports hard blockers for renaming the MD5 type.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** A SHA-256 candidate requires coordinated agreement on enrollment and OTP verification; do not assume a client-only change is interoperable. Add a correctly named helper rather than changing what the MD5-named type computes, and switch its callers.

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
