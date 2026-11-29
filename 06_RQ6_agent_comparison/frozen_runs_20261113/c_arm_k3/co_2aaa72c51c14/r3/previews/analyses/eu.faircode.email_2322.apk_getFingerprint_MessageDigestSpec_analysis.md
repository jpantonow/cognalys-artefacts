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

The one-argument helper passes SHA1 to MessageDigest.getInstance, and SHA1 was observed at that call. It is outside the reported algorithm allow-list. The subsequent digest(byte[]) call is permitted without a separate update. [C1, C2; SRC-001, SUP-001, RUN-001, SPEC-001]

## Confirmed facts

- The reported factory call resolves to java.security.MessageDigest and receives the hash parameter.
- SHA1 reached the governed call in 44 measured app runs.
- The digest represents the app package's first signature and is used for fingerprint comparisons and display.

## Unsupported hypotheses

- The fingerprint comparison could support a security-sensitive signing-identity decision, but its downstream effect is not established by the supplied source.

## Missing evidence

- What are the definitions and provenance of the fingerprint resources and other expected fingerprint values?
- What decisions do the callers of the signing-fingerprint comparison methods make?
- Are any fingerprint values relied upon across releases or outside the app?
- What conditions reach the comparison and display callers?

## Predicate assessment

### `The algorithm passed to MessageDigest.getInstance is SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SUP-001, RUN-001, SPEC-001. The one-argument helper forwards "SHA1", and runtime measurements recorded SHA1 at the governed call. That value is outside the verified rule's allow-list.

### `A digest(byte[]) computation follows acquisition of the same MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method assigns the factory result to digest and then calls digest.digest(cert). The specification permits this branch without a separate update. This assesses call order independently of the algorithm constraint.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the algorithm in isolation. Any future migration must preserve the signing-identity comparisons and account for the changed displayed fingerprint.

- The reported factory call resolves to java.security.MessageDigest and receives the hash parameter.
- SHA1 reached the governed call in 44 measured app runs.
- The digest represents the app package's first signature and is used for fingerprint comparisons and display.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3

**Strategy:** Do not change the algorithm in isolation. Any future migration must preserve the signing-identity comparisons and account for the changed displayed fingerprint.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — S1: MessageDigest usage and Java SE 26 support.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — S2: CrySL declarations and algorithm-membership constraint.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — S3: NIST guidance on SHA-1 and alternatives.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — S4: Standard digest names and output sizes.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — S5: Java SE 8 mandatory MessageDigest algorithms.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — S6: NIST SHA-1 transition timing and legacy consideration.
- [official](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html#jls-6.5.6.1) — A simple expression name can refer to an in-scope variable, parameter, or field.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — MessageDigest.getInstance(String) takes an algorithm name.
