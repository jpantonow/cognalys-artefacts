<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `lambda$downloadModels$4`

**Project:** `org.woheller69.whobird.debug_54.apk`  
**Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The governed java.security.MessageDigest.getInstance calls use the literal "MD5", which violates MessageDigestSpec's algorithm allow-list.

## Confirmed facts

- Downloader directly invokes java.security.MessageDigest.getInstance with the literal algorithm value "MD5" at four source locations and immediately invokes digest(byte[]) on the acquired instance.
- The four MD5 factory acquisitions do not satisfy MessageDigestSpec's stated algorithm allow-list.
- The digest outputs are converted to hexadecimal strings and used to decide whether downloaded or existing model artifacts are accepted, rejected, or deleted.
- The digest use implements an artifact-integrity validation gate for model and metadata files obtained from fixed URLs or already present in the application's private files directory.
- The examined bounded scan reported no identified persistence, protocol/network, cache, or identity/security sink for the derived digest value.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the expected digest strings are authoritative for the bytes currently served by the configured URLs.
- Which artifact, if any, metaModelV1MD5 represents and whether that artifact has an authoritative compatible digest value.
- Whether expected digest values or legacy accepted values are subject to an external, persisted, or cross-release compatibility contract.
- Whether each validation branch is reachable in the deployed application and whether the deployed Android provider resolves MD5 or any governed replacement algorithm.
- Whether an adversarial threat model applies to the downloaded artifacts beyond the integrity-gating behavior directly shown in source.

## Predicate assessment

### `Every governed MessageDigest factory acquisition in Downloader uses an algorithm admitted by MessageDigestSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Downloader contains four java.security.MessageDigest.getInstance calls with the literal "MD5". MessageDigestSpec admits only SHA-256, SHA-384, or SHA-512 for its algorithm predicate, so this requirement does not hold at all four source call sites.

### `Each digest(byte[]) operation in Downloader is structurally preceded by its associated MessageDigest factory acquisition.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Each of the four digest operations occurs in a chained expression of the form MessageDigest.getInstance("MD5").digest(data), so factory acquisition is evaluated before the corresponding digest(byte[]) invocation. This structural order does not make the acquisition algorithm compliant.

### `Each computed artifact digest used by Downloader's validation branches is compared with the applicable hard-coded expected digest constant or constants before the relevant acceptance or rejection decision.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The calculated model and metadata digest strings are compared with the declared model16MD5, model32MD5, metaModelMD5, and, for the pre-existing metadata-file check, metaModelV1MD5 values. Mismatches lead to deletion and failure-state assignments in the corresponding branches.

### `The fixed expected digest constants correspond to the current bytes served by their associated download URLs.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source establishes that fixed URLs, fixed expected strings, and comparisons exist, but it does not itself establish that the strings match the bytes currently served by those URLs. The supplied repository evidence does not provide a citable artifact-to-digest mapping.

### `The legacy metaModelV1MD5 value has an identified artifact and a compatible current expected digest value.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source declares and uses metaModelV1MD5 when checking a pre-existing metadata file, but it does not identify an associated artifact or another expected digest for that value.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Apply the authorized multi-file digest migration: replace all four Downloader MD5 acquisitions with SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with their policy-supplied SHA-256 values exactly; and remove the unmatched metaModelV1MD5 acceptance path. Preserve download URLs, filenames, and download control flow.

- Downloader directly invokes java.security.MessageDigest.getInstance with the literal algorithm value "MD5" at four source locations and immediately invokes digest(byte[]) on the acquired instance.
- The four MD5 factory acquisitions do not satisfy MessageDigestSpec's stated algorithm allow-list.
- The digest outputs are converted to hexadecimal strings and used to decide whether downloaded or existing model artifacts are accepted, rejected, or deleted.
- The digest use implements an artifact-integrity validation gate for model and metadata files obtained from fixed URLs or already present in the application's private files directory.
- The examined bounded scan reported no identified persistence, protocol/network, cache, or identity/security sink for the derived digest value.
- The supplied evidence establishes that changing the digest algorithm and expected constants is compatible with all deployed artifacts, prior releases, and external consumers.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: MD-CLAIM-001, MD-CLAIM-002, MD-CLAIM-003, MD-CLAIM-004, MD-CLAIM-005, MD-CLAIM-007

**Strategy:** Apply the authorized multi-file digest migration: replace all four Downloader MD5 acquisitions with SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with their policy-supplied SHA-256 values exactly; and remove the unmatched metaModelV1MD5 acceptance path. Preserve download URLs, filenames, and download control flow.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest documents digest computation through getInstance, update and digest overloads; digest(byte[]) performs a final update and completes the operation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — MD5 is a 128-bit standard message-digest algorithm name; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — SHA-2 algorithms may be used for applications employing secure hash algorithms, and NIST encourages at least SHA-256 where interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models getInstance/update/digest event patterns, and constrains `algorithm` to SHA-256, SHA-384, or SHA-512.
