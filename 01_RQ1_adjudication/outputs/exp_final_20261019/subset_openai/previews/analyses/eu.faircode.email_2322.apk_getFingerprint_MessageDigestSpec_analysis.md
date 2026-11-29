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

SHA1 reached the resolved `java.security.MessageDigest.getInstance(String)` factory call in `Helper.getFingerprint`; SHA1 is outside the MessageDigestSpec allow-list. The source of the `hash` parameter value is not established, but that does not negate the confirmed constrained-argument violation.

## Confirmed facts

- Helper.getFingerprint obtains the application's package signing certificate bytes, acquires a MessageDigest using its hash parameter, digests those certificate bytes, and returns an uppercase hexadecimal representation of all resulting digest bytes.
- The measured value reaching the governed MessageDigest factory call was SHA1 in 44 observed application runs.
- The SHA1 value measured at the governed call does not meet the exact MessageDigestSpec algorithm allow-list.
- The method catches Throwable and has a path that returns null instead of a digest-derived string.
- The bounded consumer analysis identifies comparison uses of the returned value, but does not establish the provenance of the values against which it is compared.
- The supplied target signature and supplied resolved-caller snippet have different arities, so their direct invocation relationship is unresolved in the supplied scope.

## Unsupported hypotheses

None reported.

## Missing evidence

- What declares and assigns the hash parameter, and what complete set of algorithm values can reach the factory across executions?
- Which getFingerprint overload, if any, is invoked by the one-argument caller shown in CALL-001?
- What produces the values compared against the returned fingerprint, and are they internal, persisted, cross-release, or externally supplied?
- Does any consumer outside the bounded static analysis persist, transmit, export, or security-check the returned hexadecimal digest?
- Is the certificate-digest comparison security-relevant, an identifier/display operation, a runtime discriminator, or another usage class?

## Predicate assessment

### `At the factory invocation measured at Helper.java:3307, the selected MessageDigest algorithm belongs to the MessageDigestSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001. RUN-001 measured SHA1 at the governed call. The specification allow-list admits SHA-256, SHA-384, and SHA-512; SHA1 is not a listed value.

### `On the normal path that invokes digest(cert), the MessageDigest acquisition occurs before digest(byte[]) on the same local digest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method assigns MessageDigest.getInstance(hash) to local variable digest, then invokes digest.digest(cert). The specification permits the digest(byte[]) branch directly after acquisition.

### `The target method's digest computation uses the digest(byte[]) branch with the package-signing-certificate byte array as input.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source obtains cert from info.signatures[0].toByteArray() and supplies cert to digest.digest(cert).

### `The digest usage is classified as a cache or runtime discriminator rather than as persistence, protocol, public API, fingerprint, password, or a security use.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, FLOW-001. The supplied source establishes certificate hashing and later comparison consumers, but it does not establish the purpose or complete lifecycle of the returned value. A method name and equality comparisons do not settle this classification.

### `The expected value used in comparisons of this digest result is produced internally by this repository.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001. FLOW-001 identifies comparisons involving the returned value, but does not identify the provenance of the other comparison operand.

### `The derived digest representation has no persistence, transmission, protocol, identity, or security sink.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001. FLOW-001 records recognized comparison consumers and flags persisted and transmitted as false, but its stated lexical-analysis bound says an unrecognized consumer is not evidence that the value remains in memory. The overall scope is incomplete.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not force a replacement at the generic `MessageDigest.getInstance(hash)` call until the source of `hash` and the comparison-value contract are resolved. A compatible SHA-256 migration must change the SHA-1 selection point(s) while preserving the intended algorithm-selection behavior and every established digest-value consumer contract.

- Helper.getFingerprint obtains the application's package signing certificate bytes, acquires a MessageDigest using its hash parameter, digests those certificate bytes, and returns an uppercase hexadecimal representation of all resulting digest bytes.
- The measured value reaching the governed MessageDigest factory call was SHA1 in 44 observed application runs.
- The SHA1 value measured at the governed call does not meet the exact MessageDigestSpec algorithm allow-list.
- The bounded consumer analysis identifies comparison uses of the returned value, but does not establish the provenance of the values against which it is compared.
- The supplied target signature and supplied resolved-caller snippet have different arities, so their direct invocation relationship is unresolved in the supplied scope.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-006

**Strategy:** Do not force a replacement at the generic `MessageDigest.getInstance(hash)` call until the source of `hash` and the comparison-value contract are resolved. A compatible SHA-256 migration must change the SHA-1 selection point(s) while preserving the intended algorithm-selection behavior and every established digest-value consumer contract.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; callers obtain an implementation with `getInstance`, supply input through update/digest methods, and finalize with `digest`. `digest(byte[])` is a final update followed by completion, and completion resets the digest.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#messagedigest-algorithms) — `SHA-1`, `SHA-256`, `SHA-384`, and `SHA-512` are MessageDigest algorithms with 160-, 256-, 384-, and 512-bit outputs; standard names are case-insensitive.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The source declares `SPEC java.security.MessageDigest`, defines `g1: getInstance(algorithm);`, `g2: getInstance(algorithm, _);`, and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android reference documents SHA-1, SHA-256, SHA-384, and SHA-512 support from API level 1.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST recommends transition away from SHA-1 and use of SHA-2 or SHA-3; it identifies SHA-256 as a minimum for interoperability-oriented application and protocol design.
- [primary](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html) — Imports make the imported named types or specifically named static members available by simple name; the supplied list contains no static import of a member named `hash`.
