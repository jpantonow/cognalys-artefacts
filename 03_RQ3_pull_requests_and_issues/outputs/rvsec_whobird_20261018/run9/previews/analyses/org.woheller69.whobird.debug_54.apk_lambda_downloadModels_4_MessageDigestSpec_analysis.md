<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `lambda$downloadModels$4`

**Project:** `org.woheller69.whobird.debug_54.apk`  
**Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`  
**Specification:** `MessageDigestSpec`  
**Decision:** `SAFE_INTERNAL_DIGEST_MIGRATION`  
**Review status:** `SAFE_INTERNAL_DIGEST_MIGRATION`

## Interpretation

The LLM analysis was not available as valid JSON.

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

The reviewed Downloader.java source directly invokes java.security.MessageDigest.getInstance("MD5") at four artifact-integrity verification sites. MD5 is outside the MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512, so the reported constraint predicate is violated. C-001; C-002.

## Confirmed facts

- Downloader.java contains four direct java.security.MessageDigest factory acquisitions using the literal algorithm value "MD5" at the file-check and post-download verification sites.
- The four observed MD5 factory acquisitions do not satisfy the verified MessageDigestSpec algorithm-membership requirement.
- The observed digest operations are digest(byte[]) calls over bytes read from local model or metadata files.
- The code compares computed digest strings with fixed expected constants and rejects mismatching existing or newly downloaded model files by deleting them and setting the corresponding completion flag false.
- The source implements an artifact-integrity checking workflow for downloaded model and metadata files: it downloads file bytes from fixed URL constants, writes them locally, and checks a recomputed digest against configured expected values before treating a download as finished.
- The supplied bounded analysis reports an ephemeral runtime-discriminator classification and no identified persistence, cache, identity/security, or network/protocol sink within its examined repository slice.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the remote artifacts at the configured URLs currently match their configured expected digest constants and any prospective replacement values.
- Whether any digest representation is consumed by persisted state, an earlier release, packaged content, reflection, another repository, or an external system outside the bounded examined scope.
- Whether the guarded file-check and download-completion paths execute in deployed production conditions.
- Which Android runtime and security provider serve the MessageDigest requests in deployment, and what governed algorithm support is available there.
- Whether the artifact-integrity workflow has an attacker-relevant threat model or demonstrable security impact beyond rejecting bytes that fail its configured equality checks.

## Predicate assessment

### `The MessageDigest factory calls in Downloader.java resolve to java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. Downloader.java explicitly imports java.security.MessageDigest and invokes MessageDigest.getInstance at the four digest sites.

### `Each governed MessageDigest factory invocation in Downloader.java selects an algorithm in the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. All four observed MessageDigest.getInstance calls in Downloader.java use the literal "MD5". The verified specification admits only SHA-256, SHA-384, and SHA-512 for its algorithm predicate.

### `Each observed MessageDigest digest computation is preceded by its factory acquisition in the same chained expression.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Each observed computation has the form MessageDigest.getInstance("MD5").digest(data).

### `The observed digest computations use the digest(byte[]) completion branch.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-001. Each observed digest invocation supplies the byte-array variable data. The specification models digest(byte[]) as the direct completion branch following acquisition, without requiring a separate update call.

### `Downloaded model files are accepted by the download flow only when their computed digest strings equal the configured expected digest constants for that flow.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. After each download is written and closed, the source reads the file, computes a digest, converts it to a hexadecimal string, and deletes the file and marks the download unfinished when the relevant equality check fails. The model download accepts either model16MD5 or model32MD5; the metadata download accepts metaModelMD5.

### `The governed MD5 digest computations are reached on a feasible deployed-runtime path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source contains guarded paths that perform the computations, but supplied evidence does not establish device-state conditions, user actions, network completion, or deployed-runtime execution of those paths.

### `The configured expected digest constants correspond to the exact bytes currently served by their associated download URLs.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source establishes the URLs and local constants, but the cited source evidence does not itself establish a retrieval-time correspondence between each remote artifact and its configured digest value.

### `Changing the digest representation has no persisted, cross-release, or external-consumer compatibility dependency.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001. The supplied bounded forward-slice assessment reports no persistence, cache, identity/security, or network/protocol sink, but it is explicitly bounded and does not establish the absence of consumers outside its examined scope.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Perform a single internal SHA-256 digest migration: replace all four java.security.MessageDigest MD5 acquisitions in Downloader.java with SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with the exact authorized SHA-256 values; and remove the unmatched metaModelV1MD5 acceptance path rather than retaining MD5. Preserve the download URLs, filenames, download flow, mismatch deletion, and completion-flag behavior.

- Downloader.java contains four direct java.security.MessageDigest factory acquisitions using the literal algorithm value "MD5" at the file-check and post-download verification sites.
- The four observed MD5 factory acquisitions do not satisfy the verified MessageDigestSpec algorithm-membership requirement.
- The code compares computed digest strings with fixed expected constants and rejects mismatching existing or newly downloaded model files by deleting them and setting the corresponding completion flag false.
- The source implements an artifact-integrity checking workflow for downloaded model and metadata files: it downloads file bytes from fixed URL constants, writes them locally, and checks a recomputed digest against configured expected values before treating a download as finished.
- The supplied bounded analysis reports an ephemeral runtime-discriminator classification and no identified persistence, cache, identity/security, or network/protocol sink within its examined repository slice.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C-001, C-002, C-004, C-005, C-006

**Strategy:** Perform a single internal SHA-256 digest migration: replace all four java.security.MessageDigest MD5 acquisitions in Downloader.java with SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with the exact authorized SHA-256 values; and remove the unmatched metaModelV1MD5 acceptance path rather than retaining MD5. Preserve the download URLs, filenames, download flow, mismatch deletion, and completion-flag behavior.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest documents digest computation through getInstance, update and digest overloads; digest(byte[]) performs a final update and completes the operation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — MD5 is a 128-bit standard message-digest algorithm name; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — SHA-2 algorithms may be used for applications employing secure hash algorithms, and NIST encourages at least SHA-256 where interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models getInstance/update/digest event patterns, and constrains `algorithm` to SHA-256, SHA-384, or SHA-512.
