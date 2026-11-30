<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `checkModels`

**Project:** `org.woheller69.whobird.debug_54.apk`  
**Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`  
**Specification:** `MessageDigestSpec`  
**Decision:** `FIX_SUPPORTED`  
**Review status:** `FIX_SUPPORTED`

## Interpretation

The evidence supports generating a code correction.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The four reviewed java.security.MessageDigest.getInstance calls directly use the literal algorithm "MD5", which is excluded by the verified MessageDigestSpec allow-list requiring SHA-256, SHA-384, or SHA-512.

## Confirmed facts

- Downloader.java imports java.security.MessageDigest and contains four resolved MD5 MessageDigest acquisitions followed by digest(byte[]) calls: two in checkModels and two in downloadModels.
- The verified MessageDigestSpec governs java.security.MessageDigest and requires the algorithm argument to be one of SHA-256, SHA-384, or SHA-512.
- The reviewed code uses computed digest strings as fixed-value acceptance checks for local model artifacts, deleting files or withholding successful completion when the relevant comparison fails.
- The checkModels result controls whether DownloadActivity proceeds directly to MainActivity during onResume.
- Changing the selected digest algorithm changes the raw digest size between MD5 and SHA-256, so source evidence of the expected replacement values is required to preserve these equality checks.

## Unsupported hypotheses

- The reviewed digest use is plausibly security-relevant because it gates acceptance of artifacts downloaded from fixed remote URLs, but the supplied evidence does not establish an adversary model, exploitability, or a specific security impact of MD5 in this application.

## Missing evidence

- Whether the embedded expected constants remain accurate for the current content served by the fixed URLs.
- Whether metaModelV1MD5 represents a retained cross-release artifact whose acceptance behavior must be preserved through a documented compatibility contract.
- Whether any unexamined reflection, packaged resource, external process, or prior-release state depends on the existing MD5-derived representation.
- Whether the relevant deployed Android provider configuration supports a selected governed replacement algorithm under actual deployment policy.
- Whether the MD5-based artifact validation is reached in production for each download and existing-file path.

## Predicate assessment

### `Each reviewed java.security.MessageDigest acquisition uses an algorithm admitted by the verified MessageDigestSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. All four reviewed getInstance calls use the literal "MD5", while the verified specification admits only SHA-256, SHA-384, and SHA-512.

### `Each reviewed digest(byte[]) computation is performed after acquisition of its chained MessageDigest receiver.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Each occurrence has the form MessageDigest.getInstance("MD5").digest(data), establishing acquisition before digest(byte[]) for that expression.

### `Each reviewed MessageDigest computation follows a MessageDigestSpec-conforming acquisition and digest-with-input path.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The digest(byte[]) branch is permitted after acquisition, but the required acquisition algorithm predicate is not met because every acquisition uses MD5.

### `Each computed file digest is compared with a fixed accepted digest value before the reviewed code accepts the corresponding local model file.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. checkModels compares computed model and metadata digest strings to embedded constants and returns their conjunction; downloadModels compares computed digests after download and deletes files on mismatch.

### `Each embedded accepted digest constant corresponds to the selected algorithm's output for its associated downloaded artifact.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source establishes embedded constants, fixed URLs, and comparisons, but does not establish the provenance or correctness of those constants for the remote artifacts.

### `The reviewed digest-derived values are not persisted or transmitted within the examined consumer-flow scope.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001. The supplied consumer analysis classifies the observed consumers as fixed-value comparisons and reports no identified persistence or transmission, while expressly limiting its analysis to recognized paths within a bounded lexical flow.

### `The deployed runtime has a provider that supports any prospective governed replacement algorithm.` — unknown (the evidence does not decide)

Evidence IDs: BUILD-001, WEB-001, WEB-006. The supplied build configuration establishes Android minSdk 26, but does not establish the deployed provider set or runtime behavior. Provider support is documented as provider-dependent.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Each reviewed MessageDigest computation follows a MessageDigestSpec-conforming acquisition and digest-with-input path.**
  The digest(byte[]) branch is permitted after acquisition, but the required acquisition algorithm predicate is not met because every acquisition uses MD5.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Replace all four MessageDigest MD5 acquisitions in Downloader.java with SHA-256; replace the three verified expected values with the policy-supplied SHA-256 values; and remove the unmatched metaModelV1MD5 acceptance alternative so an artifact accepted only by that legacy MD5 value is handled as a mismatch and redownloaded. This keeps the internal artifact-integrity comparison model while eliminating MD5 from every reviewed check.

- Downloader.java imports java.security.MessageDigest and contains four resolved MD5 MessageDigest acquisitions followed by digest(byte[]) calls: two in checkModels and two in downloadModels.
- The verified MessageDigestSpec governs java.security.MessageDigest and requires the algorithm argument to be one of SHA-256, SHA-384, or SHA-512.
- The reviewed code uses computed digest strings as fixed-value acceptance checks for local model artifacts, deleting files or withholding successful completion when the relevant comparison fails.
- Changing the selected digest algorithm changes the raw digest size between MD5 and SHA-256, so source evidence of the expected replacement values is required to preserve these equality checks.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-007

**Strategy:** Replace all four MessageDigest MD5 acquisitions in Downloader.java with SHA-256; replace the three verified expected values with the policy-supplied SHA-256 values; and remove the unmatched metaModelV1MD5 acceptance alternative so an artifact accepted only by that legacy MD5 value is handled as a mismatch and redownloaded. This keeps the internal artifact-integrity comparison model while eliminating MD5 from every reviewed check.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` selects an implementation; `digest(byte[])` performs final input processing and completes the digest.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented digest lengths, and standard algorithm naming is specified here.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/StandardNames.html) — Oracle notes known MD5 weaknesses and places responsibility for determining suitability on the application.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST encourages use of SHA-2 for applications requiring secure hash algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — The JDK 8 `MessageDigest` API documents its required-algorithm baseline, including SHA-256.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Algorithm availability can be provider-specific.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `java.security.MessageDigest`, declares the listed event shapes, and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"}` among its constraints.
