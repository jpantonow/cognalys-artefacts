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

The one-argument getFingerprint wrapper supplies SHA1 to the two-argument method, which passes it to java.security.MessageDigest.getInstance. SHA1 is outside the reported allowlist; runtime measurements also recorded SHA1 at the call. [SUP-002, SRC-001, RUN-001, SPEC-001]

## Confirmed facts

- The reviewed method hashes the first signing certificate returned for the app's current package and returns its digest as uppercase hexadecimal.
- If an exception or other Throwable is caught in the reviewed method, it is logged and the method returns null.
- The fingerprint is used in signing-identity comparisons and assigned to a text view.

## Unsupported hypotheses

None reported.

## Missing evidence

- What are the definitions and provenance of fingerprint_fdroid and the other compared fingerprints?
- How are the signature-comparison results used, and do any consumers impose persistence, export, interoperability, or cross-release requirements?
- Under what conditions are the fingerprint callers activated, and does the digest complete successfully on the deployed provider?

## Predicate assessment

### `The algorithm passed to MessageDigest.getInstance is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SUP-002, RUN-001, SPEC-001. The one-argument wrapper passes "SHA1" to the reviewed method, which forwards it to the factory. Runtime measurements also recorded "SHA1" at that call in 44 runs.

### `When digest(byte[]) executes, it follows acquisition of the same MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method assigns the factory result to digest and then calls digest.digest(cert). This is the permitted direct-input branch; a separate update call is not required.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** No safe digest migration is established. Any future change must account for the signing-identity comparisons and the displayed fingerprint, including their expected values and consumers.

- The reviewed method hashes the first signing certificate returned for the app's current package and returns its digest as uppercase hexadecimal.
- If an exception or other Throwable is caught in the reviewed method, it is logged and the method returns null.
- The fingerprint is used in signing-identity comparisons and assigned to a text view.
- A security impact or exploit resulting from this digest use has been established.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4

**Strategy:** No safe digest migration is established. Any future change must account for the signing-identity comparisons and the displayed fingerprint, including their expected values and consumers.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — S1: MessageDigest usage and Java SE 26 support.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — S2: CrySL declarations and algorithm-membership constraint.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — S3: NIST guidance on SHA-1 and alternatives.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — S4: Standard digest names and output sizes.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — S5: Java SE 8 mandatory MessageDigest algorithms.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — S6: NIST SHA-1 transition timing and legacy consideration.
- [official](https://docs.oracle.com/javase/specs/jls/se8/html/jls-6.html#jls-6.5.6.1) — A simple expression name can refer to an in-scope variable, including a parameter or field.
- [official](https://docs.oracle.com/javase/specs/jls/se8/html/jls-7.html#jls-7.5.3) — A single static import imports a named static member.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — MessageDigest.getInstance(String algorithm) takes an algorithm name.
