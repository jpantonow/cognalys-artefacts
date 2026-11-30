<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `lambda$downloadModels$10`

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

Four resolved java.security.MessageDigest.getInstance calls use the literal MD5, which violates the reported MessageDigest rule constraint requiring SHA-256, SHA-384, or SHA-512. These digests gate acceptance of downloaded model and meta-model artifacts before completion state is set.

## Confirmed facts

- Downloader.java contains four resolved java.security.MessageDigest.getInstance calls with the literal algorithm argument "MD5", at source lines 53, 62, 122, and 191.
- The verified MessageDigest specification governs java.security.MessageDigest and allows only SHA-256, SHA-384, and SHA-512 for its algorithm predicate.
- Each reviewed MD5 result is converted through new BigInteger(1, hash).toString(16) before comparison with a fixed digest string.
- The reviewed digest computations validate local model and meta-model files, including files written from fixed remote URLs in the download paths.
- The model and meta-model download branches delete a downloaded file when its calculated digest does not equal the accepted expected constant or constants.

## Unsupported hypotheses

- The checked source establishes artifact-validation behavior, but does not by itself establish an attacker model, exploitability, or production-path reachability.

## Missing evidence

- Whether all deployed paths that invoke these methods are reachable and execute with the shown MD5 values.
- Whether the deployed Android provider configuration accepts MD5 for these calls.
- Whether any compatibility contract outside the supplied scope depends on the MD5-derived string format or the legacy metaModelV1MD5 acceptance path.
- Whether all existing on-device model files can be invalidated and re-downloaded without violating a cross-release behavior requirement.
- Whether the remote artifact content continues to correspond to each fixed expected digest at runtime.

## Predicate assessment

### `Each reviewed MessageDigest factory call resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The imported MessageDigest type and derived call bindings resolve all four factory calls in Downloader.java to java.security.MessageDigest.

### `Each reviewed MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. All four resolved factory calls use the literal "MD5". The verified specification admits only SHA-256, SHA-384, and SHA-512.

### `Each reviewed digest computation uses digest(byte[]) after obtaining its MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Each expression invokes MessageDigest.getInstance("MD5").digest(data). The verified protocol permits digest(byte[]) after Get without a separate update call.

### `The bytes supplied to each reviewed digest computation are read from the applicable model or meta-model file.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. At lines 52, 61, 121, and 190, Files.readAllBytes(Paths.get(...File.getPath())) assigns data, and the immediately following digest call consumes data.

### `Downloaded model bytes are checked against an expected digest before the corresponding download-finished flag is set to true.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. Both download branches write remote input to a local file, read that file, compute a digest, compare its hexadecimal representation to expected constants, and set the corresponding finished flag true only in the comparison-success branch.

### `Changing the digest algorithm and expected digest representation preserves compatibility with existing local files and every external value contract.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source shows existing local files are checked against MD5 constants, including the legacy metaModelV1MD5 value, but it does not establish all compatibility requirements for existing installations or any external contract.

### `The reviewed MessageDigest paths execute in the deployed application with the shown algorithm values.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes the calls and literals, but source evidence does not establish production-path reachability or deployed provider behavior.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Replace all four governed MessageDigest.getInstance("MD5") calls in Downloader.java with SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with the exact authorized SHA-256 values; and remove the metaModelV1MD5 acceptance path and its unmatched weak-digest constant so that files accepted only by that legacy MD5 value are rejected, deleted, and re-downloaded. Preserve URLs, file names, and the existing download/validation flow.

- Downloader.java contains four resolved java.security.MessageDigest.getInstance calls with the literal algorithm argument "MD5", at source lines 53, 62, 122, and 191.
- The verified MessageDigest specification governs java.security.MessageDigest and allows only SHA-256, SHA-384, and SHA-512 for its algorithm predicate.
- Each reviewed MD5 result is converted through new BigInteger(1, hash).toString(16) before comparison with a fixed digest string.
- The reviewed digest computations validate local model and meta-model files, including files written from fixed remote URLs in the download paths.
- The model and meta-model download branches delete a downloaded file when its calculated digest does not equal the accepted expected constant or constants.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Replace all four governed MessageDigest.getInstance("MD5") calls in Downloader.java with SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with the exact authorized SHA-256 values; and remove the metaModelV1MD5 acceptance path and its unmatched weak-digest constant so that files accepted only by that legacy MD5 value are rejected, deleted, and re-downloaded. Preserve URLs, file names, and the existing download/validation flow.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` obtains an implementation; `digest(byte[])` completes a digest after a final update; and Java platform support requirements include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — The guide documents use of `getInstance`, `update`, and `digest`, including that `digest(byte[])` is a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are named message-digest algorithms; their specified digest lengths are 128, 256, 384, and 512 bits respectively; standard algorithm names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/13/docs/specs/security/standard-names.html) — The specification notes known cryptanalytic weaknesses in MD5 and assigns applications responsibility for determining whether an algorithm meets their security requirements.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android reference lists MD5, SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models `getInstance`, `update`, and `digest` calls, constrains `algorithm` to the three hyphenated SHA-2 spellings, imposes stated bounds predicates, and defines the stated event protocol.
