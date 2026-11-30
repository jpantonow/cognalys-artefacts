<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `lambda$downloadModels$4`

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

The reported constraint is violated: the complete reviewed Downloader.java source has four governed java.security.MessageDigest.getInstance calls with literal "MD5", while the MessageDigest rule permits only SHA-256, SHA-384, or SHA-512. Those digests are used to accept or reject downloaded model artifacts.

## Confirmed facts

- Downloader.java contains four java.security.MessageDigest acquisitions with the literal algorithm argument "MD5", at lines 53, 62, 122, and 191.
- Each observed MD5 acquisition is immediately used with digest(data), where data is a byte array read from either modelFile or metaModelFile.
- The digest byte arrays are converted through new BigInteger(1, hash).toString(16) before comparison with embedded hexadecimal expected-digest constants.
- The model and meta-model download branches obtain content from fixed URL constants, write it to local files, then compare a digest of the completed file with expected constants before setting the corresponding completion flag true.
- A model-digest mismatch in the download branch deletes modelFile and leaves downloadModelFinished false; a meta-model-digest mismatch deletes metaModelFile and leaves downloadMetaModelFinished false.
- The supplied digest-reference evidence verifies SHA-256 replacement values for metaModelMD5, model16MD5, and model32MD5 against their associated remote artifact URLs.
- The supplied digest-reference evidence identifies metaModelV1MD5 as unmatched and does not provide a SHA-256 replacement value for it.
- The code uses the digest comparison as an artifact acceptance check rather than merely displaying or logging the digest value.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether any of the observed source paths is reached in the deployed application and with which runtime provider configuration.
- Whether the remote content at the fixed URLs remains the same content for which the supplied expected digest mappings were established.
- What historical artifact, if any, is represented by metaModelV1MD5 and whether it has a required SHA-256 value or cross-release compatibility contract.
- Whether consumers, packaged assets, reflective paths, or external distribution processes outside the examined repository scope depend on the existing artifact-acceptance behavior.
- Which specific source digest acquisition corresponds to the detector's reported synthetic lambda$downloadModels$4 method name.

## Predicate assessment

### `Each governed MessageDigest factory invocation resolves to java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Downloader.java explicitly imports java.security.MessageDigest and invokes MessageDigest.getInstance; the supplied source-level call binding also identifies the resolved type as java.security.MessageDigest, which is the type governed by the specification.

### `Each governed MessageDigest factory algorithm argument is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. All four source invocations use the literal "MD5". The verified specification permits only SHA-256, SHA-384, and SHA-512 for its algorithm predicate.

### `Each observed digest(byte[]) invocation is ordered after its corresponding MessageDigest.getInstance invocation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. At lines 53, 62, 122, and 191, each digest(data) call is chained directly from MessageDigest.getInstance("MD5"). The specification permits the digest(byte[]) branch after acquisition without a separate update call.

### `At least one governed MessageDigest digest calculation executes on a deployed runtime path.` — unknown (the evidence does not decide)

Evidence IDs: . The source contains download and model-check paths, but source evidence alone does not establish that any such path executes in a deployed application.

### `The deployed runtime provider supports the literal MD5 acquisition used by the source.` — unknown (the evidence does not decide)

Evidence IDs: . The source catches NoSuchAlgorithmException, but the supplied evidence does not identify the deployed Android runtime or configured security provider.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Replace every MessageDigest MD5 acquisition used by these artifact-integrity checks with SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with the authorized exact SHA-256 values; and remove the unmatched metaModelV1MD5 acceptance path rather than retaining MD5. Preserve URLs, file names, download sequencing, mismatch deletion, completion flags, and error paths. No Android fallback is required for SHA-256.

- Downloader.java contains four java.security.MessageDigest acquisitions with the literal algorithm argument "MD5", at lines 53, 62, 122, and 191.
- Each observed MD5 acquisition is immediately used with digest(data), where data is a byte array read from either modelFile or metaModelFile.
- The digest byte arrays are converted through new BigInteger(1, hash).toString(16) before comparison with embedded hexadecimal expected-digest constants.
- The model and meta-model download branches obtain content from fixed URL constants, write it to local files, then compare a digest of the completed file with expected constants before setting the corresponding completion flag true.
- A model-digest mismatch in the download branch deletes modelFile and leaves downloadModelFinished false; a meta-model-digest mismatch deletes metaModelFile and leaves downloadMetaModelFinished false.
- The supplied digest-reference evidence verifies SHA-256 replacement values for metaModelMD5, model16MD5, and model32MD5 against their associated remote artifact URLs.
- The supplied digest-reference evidence identifies metaModelV1MD5 as unmatched and does not provide a SHA-256 replacement value for it.
- The code uses the digest comparison as an artifact acceptance check rather than merely displaying or logging the digest value.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4, C5, C6, C7, C8

**Strategy:** Replace every MessageDigest MD5 acquisition used by these artifact-integrity checks with SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with the authorized exact SHA-256 values; and remove the unmatched metaModelV1MD5 acceptance path rather than retaining MD5. Preserve URLs, file names, download sequencing, mismatch deletion, completion flags, and error paths. No Android fallback is required for SHA-256.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest documents digest computation through getInstance, update and digest overloads; digest(byte[]) performs a final update and completes the operation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — MD5 is a 128-bit standard message-digest algorithm name; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — SHA-2 algorithms may be used for applications employing secure hash algorithms, and NIST encourages at least SHA-256 where interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models getInstance/update/digest event patterns, and constrains `algorithm` to SHA-256, SHA-384, or SHA-512.
