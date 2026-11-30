<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `checkModels`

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

The reported constraint is violated because four resolved java.security.MessageDigest.getInstance calls select literal MD5, which is outside the rule's SHA-256/SHA-384/SHA-512 allow-list.

## Confirmed facts

- Downloader.java contains four resolved java.security.MessageDigest factory acquisitions with the literal algorithm argument "MD5".
- The two MessageDigest computations in checkModels digest the complete byte arrays read from the local model and meta-model files.
- The checkModels digest strings are used as fixed-value acceptance checks that determine file deletion and the returned readiness boolean.
- The download flow computes MD5 values over downloaded model artifacts and deletes an artifact when its computed value does not match the applicable hard-coded expected value.
- The verified MessageDigest specification is scoped to java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 for its algorithm predicate.
- The reviewed digest use is an artifact-acceptance check over app-private model files obtained by a network download flow.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the configured remote URLs still serve the artifact versions represented by the hard-coded expected digest constants.
- What artifact, if any, metaModelV1MD5 represents and whether an installed legacy file matching it must remain accepted.
- Whether earlier application releases created files whose MD5-based acceptance must remain compatible with later releases.
- Whether the reviewed checks execute in deployed use under the relevant file-existence, user-interaction, and network conditions.
- Which deployed Android provider supplies MessageDigest implementations and what support constraints apply at runtime.

## Predicate assessment

### `Each reviewed java.security.MessageDigest.getInstance invocation selects an algorithm in the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Downloader.java invokes the governed factory with the literal "MD5" at four sites. MD5 is not in the verified specification's allow-list.

### `Each reviewed digest(byte[]) computation follows acquisition of its MessageDigest receiver through getInstance and uses a protocol branch permitted by the specification.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Each reviewed computation is a chained MessageDigest.getInstance("MD5").digest(data) expression. The specification permits digest(byte[]) after Get without a separate update call.

### `The MessageDigest factory and digest calls under review resolve to java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Downloader.java imports java.security.MessageDigest and uses its getInstance factory and digest(byte[]) calls; the verified specification governs that type.

### `The fixed digest constants used to accept the downloaded artifacts correspond to the intended artifacts under a replacement digest algorithm.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The supplied source establishes the constants and comparisons, but source alone does not establish the current content or release identity of the remote URL resources, nor replacement-algorithm values for all accepted constants.

### `The reviewed MD5 factory calls execute on a reachable deployed-runtime path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, CALL-001, CALL-002. The source contains callers and download paths, but supplied evidence does not establish deployed-runtime execution of these branches or the relevant file-existence and user-interaction conditions.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Perform the authorized SHA-256 migration for all four artifact-acceptance computations; replace metaModelMD5, model16MD5, and model32MD5 with their policy-supplied SHA-256 values exactly; and remove the unmatched metaModelV1MD5 acceptance alternative. Do not retain an MD5 fallback.

- Downloader.java contains four resolved java.security.MessageDigest factory acquisitions with the literal algorithm argument "MD5".
- The checkModels digest strings are used as fixed-value acceptance checks that determine file deletion and the returned readiness boolean.
- The download flow computes MD5 values over downloaded model artifacts and deletes an artifact when its computed value does not match the applicable hard-coded expected value.
- The verified MessageDigest specification is scoped to java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 for its algorithm predicate.
- The reviewed digest use is an artifact-acceptance check over app-private model files obtained by a network download flow.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Perform the authorized SHA-256 migration for all four artifact-acceptance computations; replace metaModelMD5, model16MD5, and model32MD5 with their policy-supplied SHA-256 values exactly; and remove the unmatched metaModelV1MD5 acceptance alternative. Do not retain an MD5 fallback.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` selects an implementation; `digest(byte[])` performs final input processing and completes the digest.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented digest lengths, and standard algorithm naming is specified here.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/StandardNames.html) — Oracle notes known MD5 weaknesses and places responsibility for determining suitability on the application.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST encourages use of SHA-2 for applications requiring secure hash algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — The JDK 8 `MessageDigest` API documents its required-algorithm baseline, including SHA-256.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Algorithm availability can be provider-specific.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `java.security.MessageDigest`, declares the listed event shapes, and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"}` among its constraints.
