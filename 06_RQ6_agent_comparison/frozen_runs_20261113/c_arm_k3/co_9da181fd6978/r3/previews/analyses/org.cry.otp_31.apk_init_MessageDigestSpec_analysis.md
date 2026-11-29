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

The constructor passes the literal MD5 to MessageDigest.getInstance, violating the reported algorithm allow-list. MD5 was also observed at the call in a measured run. [C1, C2; SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The reviewed constructor requests MD5 from java.security.MessageDigest, contrary to the verified rule's algorithm allow-list.
- MD5 reached the governed call in one measured app run.
- The digest is used to derive an mOTP secret and a one-time password; the derived secret is also displayed by the profile secret action.
- The repository's lexical rename assessment reports hard blockers for renaming MD5.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which verifier or other counterpart consumes the generated mOTP, and what algorithm and value format does it require?
- Whether a client-only algorithm change would remain interoperable with existing mOTP profiles and their verifiers.
- What provider and input values were involved in the measured runtime call, and what practical security impact, if any, follows from this use?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384 or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The constructor passes the literal "MD5" to java.security.MessageDigest.getInstance; a runtime measurement also observed MD5 at that call.

### `On the successful digest path, the factory call precedes update, and update precedes digest on the same MessageDigest object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor calls getInstance, update(byte[]) and digest() in that order. This confirms the call order separately from the failed algorithm constraint; MD5 does not satisfy the rule's Get predicate.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Determine the verifier’s mOTP requirements and an authorized migration strategy before changing the digest. A client-only substitution would change the derived secret and OTP values; verifier compatibility is not established.

- The reviewed constructor requests MD5 from java.security.MessageDigest, contrary to the verified rule's algorithm allow-list.
- MD5 reached the governed call in one measured app run.
- The digest is used to derive an mOTP secret and a one-time password; the derived secret is also displayed by the profile secret action.
- The supplied evidence does not establish an exploitable weakness or an external verifier's compatibility requirements.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C3, C4

**Strategy:** Determine the verifier’s mOTP requirements and an authorized migration strategy before changing the digest. A client-only substitution would change the derived secret and OTP values; verifier compatibility is not established.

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
- [official](https://www.rfc-editor.org/info/rfc1321/) — MD5 produces a 128-bit message digest.
