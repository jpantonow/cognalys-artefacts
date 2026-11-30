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

The governed java.security.MessageDigest.getInstance calls in Downloader.java use the literal MD5, which violates the MessageDigestSpec algorithm allow-list requiring SHA-256, SHA-384, or SHA-512. The digest values gate acceptance and deletion of downloaded model artifacts, making this an internal artifact-integrity check. (CLM-001, CLM-005, CLM-008)

## Confirmed facts

- Downloader.java imports java.security.MessageDigest and contains four resolved MessageDigest.getInstance("MD5").digest(data) computations: two in checkModels and two in downloadModels.
- The two MD5 computations in checkModels hash complete byte arrays read from local model.tflite and metaModel.tflite files.
- checkModels accepts a model digest matching either model16MD5 or model32MD5 and accepts a metadata-model digest matching either metaModelMD5 or metaModelV1MD5; otherwise it deletes an existing mismatching file.
- downloadModels downloads model artifacts from fixed HTTPS URLs, hashes the downloaded local files with MD5, and only sets the corresponding completion flag after the applicable expected-value comparison succeeds.
- The reviewed digest usage is an artifact-integrity validation mechanism: digest comparisons control whether downloaded or locally retained model artifacts are accepted or deleted.
- DownloadActivity.onResume uses a successful checkModels result to reveal the start UI and navigate to MainActivity.
- The verified MessageDigestSpec permits the getInstance followed by digest(byte[]) branch, but requires the acquisition algorithm to be SHA-256, SHA-384, or SHA-512.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the exact remote artifact bytes currently match the fixed MD5 constants and what governed-algorithm expected values correspond to those bytes.
- Whether metaModelV1MD5 corresponds to a retained historical artifact and whether any compatibility requirement depends on accepting that artifact.
- Whether any persisted, packaged, reflective, external, or cross-release consumer depends on the current digest representation beyond the bounded analyzed flow.
- Whether the relevant digest paths execute in the deployed runtime and which configured Android security provider implements the requested algorithms.
- Whether the verified master-branch CrySL source is the exact rule revision used by the reporting detector.

## Predicate assessment

### `Each governed MessageDigest factory acquisition uses an algorithm in the specification allow-list {"SHA-256", "SHA-384", "SHA-512"}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. All four resolved java.security.MessageDigest.getInstance calls in Downloader.java use the literal "MD5", including the two calls in checkModels. MD5 is not in the verified specification allow-list.

### `Each digest(byte[]) computation is preceded by a MessageDigest factory acquisition in its expression chain.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The four digest calls are direct chained calls of the form MessageDigest.getInstance("MD5").digest(data), including both computations in checkModels.

### `The computed digest strings are compared with the expected digest constants before checkModels reports valid models.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, FLOW-001. checkModels converts each digest to a string, compares the model value with model16MD5 or model32MD5 and the metadata value with metaModelMD5 or metaModelV1MD5, and returns the conjunction of those comparisons.

### `The expected digest constants correspond to the current bytes served by their associated download URLs.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source defines fixed URLs and fixed MD5 constants, but the supplied catalogued source evidence does not establish the current remote bytes or recompute their digests.

### `The reviewed checkModels digest operations use an explicit update call before digest(byte[]).` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. No explicit update call occurs in checkModels. This is not an order defect for the verified protocol because digest(byte[]) is a permitted branch after acquisition and supplies final input itself.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The reviewed checkModels digest operations use an explicit update call before digest(byte[]).**
  No explicit update call occurs in checkModels. This is not an order defect for the verified protocol because digest(byte[]) is a permitted branch after acquisition and supplies final input itself.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Apply the authorized internal digest migration consistently to all four governed MD5 computations in Downloader.java: use SHA-256 and the policy-supplied verified replacement constants for the three current download artifacts; remove the unmatched metaModelV1MD5 acceptance path so a retained file accepted only by that legacy value is rejected and downloaded again. This retains the existing download URLs, filenames, validation flow, acceptance/deletion behavior, and boolean validation outcome.

- Downloader.java imports java.security.MessageDigest and contains four resolved MessageDigest.getInstance("MD5").digest(data) computations: two in checkModels and two in downloadModels.
- checkModels accepts a model digest matching either model16MD5 or model32MD5 and accepts a metadata-model digest matching either metaModelMD5 or metaModelV1MD5; otherwise it deletes an existing mismatching file.
- downloadModels downloads model artifacts from fixed HTTPS URLs, hashes the downloaded local files with MD5, and only sets the corresponding completion flag after the applicable expected-value comparison succeeds.
- The reviewed digest usage is an artifact-integrity validation mechanism: digest comparisons control whether downloaded or locally retained model artifacts are accepted or deleted.
- The verified MessageDigestSpec permits the getInstance followed by digest(byte[]) branch, but requires the acquisition algorithm to be SHA-256, SHA-384, or SHA-512.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-008

**Strategy:** Apply the authorized internal digest migration consistently to all four governed MD5 computations in Downloader.java: use SHA-256 and the policy-supplied verified replacement constants for the three current download artifacts; remove the unmatched metaModelV1MD5 acceptance path so a retained file accepted only by that legacy value is rejected and downloaded again. This retains the existing download URLs, filenames, validation flow, acceptance/deletion behavior, and boolean validation outcome.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` selects an implementation; `digest(byte[])` performs final input processing and completes the digest.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented digest lengths, and standard algorithm naming is specified here.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/StandardNames.html) — Oracle notes known MD5 weaknesses and places responsibility for determining suitability on the application.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST encourages use of SHA-2 for applications requiring secure hash algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — The JDK 8 `MessageDigest` API documents its required-algorithm baseline, including SHA-256.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Algorithm availability can be provider-specific.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `java.security.MessageDigest`, declares the listed event shapes, and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"}` among its constraints.
