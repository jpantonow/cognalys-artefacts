<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `<init>`

**Project:** `org.cry.otp_31.apk`  
**Class:** `org.cry.otp.MD5`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The reported MessageDigest.getInstance call selects the literal MD5, outside the detector's accepted SHA-2 algorithm list. The subsequent update and digest calls follow the documented rule sequence; the reported violation is the algorithm constraint. [C1, C2; SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The verified MessageDigest rule admits only SHA-256, SHA-384, and SHA-512 as literal factory algorithm names.
- MD5 reached the governed call in one measured application run; the measurement does not identify the caller or establish security impact.
- The reported digest participates in generating an mOTP and a displayed mOTP secret.
- The source catches NoSuchAlgorithmException and stores an empty string as the hexadecimal result.

## Unsupported hypotheses

None reported.

## Missing evidence

- What verifier receives or checks the generated mOTP, and what algorithm and values does it require?
- How is the displayed mOTP secret provisioned or used outside this application?
- Which caller reached the measured factory call in the recorded run?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The constructor passes the literal MD5; the runtime measurement also recorded MD5 at this call in one run.

### `On the successful digest-computation path, acquisition is followed by an update on the acquired instance and then digest().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source performs these calls in order on the same local MessageDigest instance. This establishes the structural sequence, not satisfaction of the separate algorithm constraint.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not replace MD5 in the client alone without establishing the mOTP verifier and provisioning contracts. A compatible migration would need to account for existing secrets and verifiers.

- The verified MessageDigest rule admits only SHA-256, SHA-384, and SHA-512 as literal factory algorithm names.
- MD5 reached the governed call in one measured application run; the measurement does not identify the caller or establish security impact.
- The reported digest participates in generating an mOTP and a displayed mOTP secret.
- The supplied source does not establish a particular external verifier or its expected digest contract.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C3, C4

**Strategy:** Do not replace MD5 in the client alone without establishing the mOTP verifier and provisioning contracts. A compatible migration would need to account for existing secrets and verifiers.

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
- [official](https://www.rfc-editor.org/rfc/rfc1321) — RFC 1321 specifies the MD5 message-digest algorithm.
