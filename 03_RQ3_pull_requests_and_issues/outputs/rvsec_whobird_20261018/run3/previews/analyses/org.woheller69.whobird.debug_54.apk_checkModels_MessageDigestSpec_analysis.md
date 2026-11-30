<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `checkModels`

**Project:** `org.woheller69.whobird.debug_54.apk`  
**Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The reported constraint violation is established: Downloader.java directly invokes java.security.MessageDigest.getInstance("MD5") at four file-verification locations, including the two checkModels calls, while MessageDigestSpec permits only SHA-256, SHA-384, or SHA-512. The resulting digest comparisons govern retention or deletion of downloaded model artifacts and the boolean gate used by callers.

## Confirmed facts

- Downloader.java contains four compile-time MD5 acquisitions through MessageDigest.getInstance("MD5"): two in checkModels and two in downloadModels.
- The four observed digest invocations use the digest(byte[]) overload with the complete byte array read from the corresponding local model file.
- The checked digest values are compared against source-defined constant strings rather than against values obtained at the comparison site from a network response or another process.
- The verified MessageDigestSpec allow-list admits SHA-256, SHA-384, and SHA-512, but not MD5.
- The source contains a local legacy metadata acceptance alternative, metaModelV1MD5, whose origin and artifact association are not established by the supplied source.

## Unsupported hypotheses

- The observed use is consistent with an artifact-verification mechanism because downloaded or existing model artifacts are retained or deleted based on comparisons of their computed digests to fixed values.

## Missing evidence

- Whether the fixed expected MD5 constants correspond to the bytes currently available at the configured remote URLs.
- Whether the legacy metaModelV1MD5 acceptance path corresponds to an artifact that must remain accepted.
- Whether any unexamined persisted, packaged, reflective, or external consumer depends on the existing digest representation.
- Which Android runtime provider configuration is deployed and whether it supports a candidate replacement algorithm.
- Whether the observed artifact-verification flow is attacker-relevant in the deployed application and therefore establishes a runtime security impact.
- Whether the detector's bundled CrySL revision is identical to the supplied verified specification revision.

## Predicate assessment

### `Each observed MessageDigest factory acquisition resolves to the java.security.MessageDigest type governed by MessageDigestSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source explicitly imports java.security.MessageDigest and invokes MessageDigest.getInstance("MD5") at four locations; the specification governs java.security.MessageDigest.

### `The algorithm selected at every observed java.security.MessageDigest factory acquisition belongs to the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Each of the four observed getInstance calls has the compile-time literal argument "MD5", while the verified specification admits only SHA-256, SHA-384, and SHA-512.

### `Each observed checkModels digest computation invokes digest(byte[]) after its MessageDigest factory acquisition.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The two checkModels computations directly chain MessageDigest.getInstance("MD5").digest(data). The specification permits the digest(byte[]) branch without a separate update call after a Get event.

### `Each observed checkModels MessageDigest computation follows a fully conforming MessageDigestSpec protocol path.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Although the direct digest(byte[]) ordering branch is present, the required Get event includes the algorithm allow-list predicate, which the literal MD5 arguments do not satisfy.

### `The supplied source establishes that the existing fixed expected digest constants correspond to the current bytes served by their configured download URLs.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source establishes the fixed URLs, local constants, and comparisons, but it does not contain the remote artifact bytes or a verifiable mapping from those bytes to the constants.

### `The supplied evidence establishes that SHA-256 is available from the provider used by the deployed Android runtime.` — unknown (the evidence does not decide)

Evidence IDs: SRC-003, BUILD-001, WEB-005, WEB-006. The build configuration establishes a minimum Android SDK level, but the supplied source does not identify the deployed provider set or demonstrate SHA-256 acquisition on that runtime. General JDK documentation does not establish Android-provider behavior for this application.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Each observed checkModels MessageDigest computation follows a fully conforming MessageDigestSpec protocol path.**
  Although the direct digest(byte[]) ordering branch is present, the required Get event includes the algorithm allow-list predicate, which the literal MD5 arguments do not satisfy.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Perform the authorized internal digest migration across all four MessageDigest acquisitions in Downloader.java: use SHA-256 and the policy-supplied expected SHA-256 values for the three verified current artifacts. Remove the unmatched legacy metaModelV1MD5 acceptance alternative rather than retaining an MD5 path; this intentionally causes a locally retained legacy-only metadata artifact to be rejected and redownloaded. Preserve URLs, filenames, download flow, mismatch deletion, completion flags, and the boolean artifact-acceptance gate.

- Downloader.java contains four compile-time MD5 acquisitions through MessageDigest.getInstance("MD5"): two in checkModels and two in downloadModels.
- The checked digest values are compared against source-defined constant strings rather than against values obtained at the comparison site from a network response or another process.
- The observed use is consistent with an artifact-verification mechanism because downloaded or existing model artifacts are retained or deleted based on comparisons of their computed digests to fixed values.
- The verified MessageDigestSpec allow-list admits SHA-256, SHA-384, and SHA-512, but not MD5.
- The source contains a local legacy metadata acceptance alternative, metaModelV1MD5, whose origin and artifact association are not established by the supplied source.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-006, CLM-007

**Strategy:** Perform the authorized internal digest migration across all four MessageDigest acquisitions in Downloader.java: use SHA-256 and the policy-supplied expected SHA-256 values for the three verified current artifacts. Remove the unmatched legacy metaModelV1MD5 acceptance alternative rather than retaining an MD5 path; this intentionally causes a locally retained legacy-only metadata artifact to be rejected and redownloaded. Preserve URLs, filenames, download flow, mismatch deletion, completion flags, and the boolean artifact-acceptance gate.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` selects an implementation; `digest(byte[])` performs final input processing and completes the digest.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented digest lengths, and standard algorithm naming is specified here.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/StandardNames.html) — Oracle notes known MD5 weaknesses and places responsibility for determining suitability on the application.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST encourages use of SHA-2 for applications requiring secure hash algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — The JDK 8 `MessageDigest` API documents its required-algorithm baseline, including SHA-256.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Algorithm availability can be provider-specific.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `java.security.MessageDigest`, declares the listed event shapes, and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"}` among its constraints.
