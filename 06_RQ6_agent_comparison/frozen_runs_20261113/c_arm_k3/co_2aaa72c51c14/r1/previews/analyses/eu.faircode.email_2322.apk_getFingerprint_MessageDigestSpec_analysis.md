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

The governed MessageDigest factory received SHA1 in 44 measured runs, outside the detector's accepted algorithm list. The one-argument getFingerprint overload also passes SHA1 to the governed call. The subsequent digest(byte[]) sequence is permitted. [C1, C2; SUP-001, SRC-001, RUN-001, SPEC-001]

## Confirmed facts

- SHA1 reached the governed factory call in 44 measured app runs.
- The target hashes the installed app package's first signature and returns a hexadecimal fingerprint or null on a caught failure.
- The fingerprint is used in two comparisons and is also passed to a fingerprint text view.
- A comparison in isSignedByFDroid obtains its expected value from R.string.fingerprint_fdroid.

## Unsupported hypotheses

None reported.

## Missing evidence

- What are the values and origins of the fingerprint resources and the other comparison's fingerprint array?
- How are the comparison results used, and do they enforce a security or identity decision?
- Do any external or cross-release contracts depend on the fingerprint's current value or format?
- Which execution paths activate the comparisons and fingerprint display, and which source route produced the measured runtime value?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SUP-001, RUN-001, SPEC-001. The runtime measurement records SHA1 at the governed call. The one-argument overload also passes the literal SHA1 to the reviewed method; SHA1 is outside the verified rule's allow-list.

### `On a successful factory call, digest(byte[]) follows acquisition on the same MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method assigns the factory result to digest and then calls digest.digest(cert). A separate update is not required for this overload. The observed SHA1 value nevertheless fails the acquisition's algorithm constraint.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the digest in isolation: the existing signature comparisons depend on expected fingerprint values. A migration requires the trusted certificate material and all comparison values needed to preserve those checks.

- SHA1 reached the governed factory call in 44 measured app runs.
- The target hashes the installed app package's first signature and returns a hexadecimal fingerprint or null on a caught failure.
- The fingerprint is used in two comparisons and is also passed to a fingerprint text view.
- A comparison in isSignedByFDroid obtains its expected value from R.string.fingerprint_fdroid.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C3, C4

**Strategy:** Do not change the digest in isolation: the existing signature comparisons depend on expected fingerprint values. A migration requires the trusted certificate material and all comparison values needed to preserve those checks.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — S1: MessageDigest usage and Java SE 26 support.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — S2: CrySL declarations and algorithm-membership constraint.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — S3: NIST guidance on SHA-1 and alternatives.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — S4: Standard digest names and output sizes.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — S5: Java SE 8 mandatory MessageDigest algorithms.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — S6: NIST SHA-1 transition timing and legacy consideration.
- [official](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html) — A simple expression name can resolve to an in-scope variable, parameter, or field.
- [official](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html) — Import declarations distinguish imported types from imported static members.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — `MessageDigest.getInstance(String algorithm)` accepts the requested digest algorithm name.
