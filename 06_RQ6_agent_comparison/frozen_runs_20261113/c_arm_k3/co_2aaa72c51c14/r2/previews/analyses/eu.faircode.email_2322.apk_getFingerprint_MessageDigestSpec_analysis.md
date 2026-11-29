<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getFingerprint`

**Project:** `eu.faircode.email_2322.apk`  
**Class:** `eu.faircode.email.Helper`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

## Confirmed cause

MessageDigest.getInstance receives SHA1, which is outside the detector's reported allowed algorithm set. The SHA1 value was measured at the governed call, and the repository wrapper also supplies it. [C1, C3, C4]

## Confirmed facts

- The reviewed factory call is java.security.MessageDigest.getInstance(hash), with hash declared as a String parameter.
- The method returns null after logging a caught Throwable.
- The repository reference listing identifies the SHA1 wrapper, two fingerprint-comparison callers, and a fingerprint text-view caller.
- The measured SHA1 value violates the verified CrySL algorithm allow-list; the finding alone does not establish an exploit or security impact.

## Unsupported hypotheses

- The isSignedByFDroid comparison may have security relevance, but the supplied excerpts do not establish its downstream effect.

## Missing evidence

- What are the full comparison contexts and the uses of their boolean results?
- What values and origins do the expected fingerprints have, including R.string.fingerprint_fdroid and the other fingerprint array?
- Do external or cross-release consumers depend on the existing fingerprint representation?
- Which caller supplied SHA1 in the measured runs? The repository declined the runtime trace request because it requires observing a running program.
- What security impact, if any, follows from the identified fingerprint comparisons?

## Predicate assessment

### `The algorithm passed to MessageDigest.getInstance is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SUP-001, RUN-001, SPEC-001. The runtime measurement records SHA1 at the governed call. The repository's one-argument wrapper also passes the literal SHA1 to the reviewed method.

### `When the digest computation is reached, MessageDigest acquisition precedes digest(byte[]) on the acquired object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source assigns the factory result to digest and then invokes digest(cert) on that object. A separate update is not required for this branch. This structural order does not make the SHA1 acquisition satisfy the algorithm constraint.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the fingerprint algorithm until the comparison values and their consumers are established. A client-only change could make existing comparisons fail.

- The repository reference listing identifies the SHA1 wrapper, two fingerprint-comparison callers, and a fingerprint text-view caller.
- The measured SHA1 value violates the verified CrySL algorithm allow-list; the finding alone does not establish an exploit or security impact.
- The isSignedByFDroid comparison may have security relevance, but the supplied excerpts do not establish its downstream effect.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C3, C4, C5

**Strategy:** Do not change the fingerprint algorithm until the comparison values and their consumers are established. A client-only change could make existing comparisons fail.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — S1: MessageDigest usage and Java SE 26 support.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — S2: CrySL declarations and algorithm-membership constraint.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — S3: NIST guidance on SHA-1 and alternatives.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — S4: Standard digest names and output sizes.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — S5: Java SE 8 mandatory MessageDigest algorithms.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — S6: NIST SHA-1 transition timing and legacy consideration.
- [official](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html#jls-7.5) — The supplied imports do not establish a declaring type for `hash`.
- [official](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html#jls-6.5.6.1) — A simple expression name can refer to an in-scope variable or field.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — `MessageDigest.getInstance` accepts an algorithm name and throws `NoSuchAlgorithmException` when no provider supports it.
