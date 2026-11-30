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
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The governed java.security.MessageDigest factory calls in Downloader.java pass the literal algorithm "MD5", which is outside the verified MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512. The reviewed digest(byte[]) sequencing is otherwise permitted; the confirmed defect is the algorithm argument constraint.

## Confirmed facts

- Downloader.java contains four reviewed java.security.MessageDigest.getInstance("MD5") acquisitions, each immediately followed by digest(data).
- MessageDigestSpec governs java.security.MessageDigest and requires the algorithm argument to be one of SHA-256, SHA-384, or SHA-512.
- The reviewed digest computations participate in file-acceptance decisions for local model and meta-model artifacts: mismatches cause deletion or unsuccessful completion state, while matches permit successful validity/completion outcomes.
- The supplied bounded repository analysis reports no derived-digest sink categorized as persistence, cache, identity/security, or network/protocol.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the embedded expected values match the current bytes served by the three configured remote URLs.
- Whether metaModelV1MD5 represents a still-required persisted or cross-release artifact contract.
- Whether any consumer of the expected or derived digest representation exists outside the bounded repository analysis, including packaged, reflective, external, or previous-release consumers.
- Whether the reviewed paths execute in the deployed application and whether the deployed provider supports the requested algorithms.
- Whether an attacker can influence downloaded or locally stored artifact bytes in the relevant deployment threat model.

## Predicate assessment

### `Each reviewed java.security.MessageDigest acquisition uses an algorithm admitted by the verified MessageDigestSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Downloader.java invokes MessageDigest.getInstance("MD5") at lines 53, 62, 122, and 191. The verified specification admits SHA-256, SHA-384, and SHA-512 for the algorithm predicate, not MD5.

### `Each reviewed digest(byte[]) invocation occurs directly after its MessageDigest acquisition on the same chained expression.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. All four reviewed digest computations have the form MessageDigest.getInstance("MD5").digest(data). The specification permits the digest(byte[]) branch after acquisition without a separate update call.

### `The digest result of each reviewed local model or meta-model file is converted to a hexadecimal string and compared with an embedded expected digest before the code accepts that file as valid.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. checkModels computes digest strings for existing files and compares them with model16MD5/model32MD5 or metaModelMD5/metaModelV1MD5. The download branches compute the downloaded file's digest and, on mismatch, delete the file and leave the corresponding completion flag false.

### `The fixed expected digest constants in Downloader.java correspond to the current bytes served by their associated URLs.` — unknown (the evidence does not decide)

Evidence IDs: . The source associates fixed URLs, file names, and MD5 constants, but it does not establish the current remote bytes or demonstrate that every embedded expected value matches those bytes.

### `The bounded repository forward-slice reports no persistence, cache, identity/security, or network/protocol sink for the derived digest value.` — confirmed (the requirement holds)

Evidence IDs: FLOW-001. The supplied bounded lexical forward-slice classifies the value as an ephemeral runtime discriminator and reports no blocking sinks in those categories. This establishes the stated bounded-scan result, not universal absence outside that scope.

### `The reviewed artifact-integrity check is reachable in the deployed application with the observed MD5 algorithm selections.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied source establishes the calls and their literal arguments, but does not establish deployed runtime reachability or provider behavior.

### `All consumers and cross-release contracts for the digest representation are confined to the examined repository scope.` — unknown (the evidence does not decide)

Evidence IDs: . The source and bounded value-flow evidence do not establish the absence of packaged, reflective, external, or prior-release consumers of the expected digest representation.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Migrate all four reviewed MessageDigest acquisitions in Downloader.java from MD5 to SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with the maintainer-authorized SHA-256 values exactly as supplied; and remove the unmatched metaModelV1MD5 acceptance path so it is treated as a mismatch and follows the existing refresh flow. Do not change URLs, filenames, or download control flow, and do not retain an MD5 fallback.

- Downloader.java contains four reviewed java.security.MessageDigest.getInstance("MD5") acquisitions, each immediately followed by digest(data).
- MessageDigestSpec governs java.security.MessageDigest and requires the algorithm argument to be one of SHA-256, SHA-384, or SHA-512.
- The reviewed digest computations participate in file-acceptance decisions for local model and meta-model artifacts: mismatches cause deletion or unsuccessful completion state, while matches permit successful validity/completion outcomes.
- The supplied bounded repository analysis reports no derived-digest sink categorized as persistence, cache, identity/security, or network/protocol.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4

**Strategy:** Migrate all four reviewed MessageDigest acquisitions in Downloader.java from MD5 to SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with the maintainer-authorized SHA-256 values exactly as supplied; and remove the unmatched metaModelV1MD5 acceptance path so it is treated as a mismatch and follows the existing refresh flow. Do not change URLs, filenames, or download control flow, and do not retain an MD5 fallback.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest documents digest computation through getInstance, update and digest overloads; digest(byte[]) performs a final update and completes the operation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — MD5 is a 128-bit standard message-digest algorithm name; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — SHA-2 algorithms may be used for applications employing secure hash algorithms, and NIST encourages at least SHA-256 where interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models getInstance/update/digest event patterns, and constrains `algorithm` to SHA-256, SHA-384, or SHA-512.
